using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Reflection;
using System.Threading.Tasks;
using System.Web.Script.Serialization;
using System.Windows.Forms;
using Microsoft.Web.WebView2.Core;
using Microsoft.Web.WebView2.WinForms;

[assembly: AssemblyTitle("Malaz – Editor Darúdžhistánu")]
[assembly: AssemblyDescription("Desktop map editor with bundled Darujhistan city and assets")]
[assembly: AssemblyProduct("Malaz Editor")]
[assembly: AssemblyVersion("0.5.0.0")]
[assembly: AssemblyFileVersion("0.5.0.0")]

internal static class Program
{
    [STAThread]
    private static void Main(string[] args)
    {
        int zipIndex = Array.IndexOf(args, "--check-zip");
        string checkZip = zipIndex >= 0 && zipIndex + 1 < args.Length ? Path.GetFullPath(args[zipIndex + 1]) : null;
        bool check = Array.IndexOf(args, "--check") >= 0 || zipIndex >= 0;
        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);
        try { Application.Run(new EditorWindow(check, checkZip)); }
        catch (Exception ex)
        {
            if (check) File.WriteAllText(Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "native-check.json"),
                new JavaScriptSerializer().Serialize(new { success = false, error = ex.ToString() }));
            else MessageBox.Show("Editor se nepodařilo spustit.\n\n" + ex.Message,
                "Malaz Editor", MessageBoxButtons.OK, MessageBoxIcon.Error);
            Environment.ExitCode = 1;
        }
    }
}

internal sealed class EditorWindow : Form
{
    private readonly WebView2 web = new WebView2();
    private readonly bool check;
    private readonly string checkZipPath;
    private readonly string root = AppDomain.CurrentDomain.BaseDirectory;
    private readonly JavaScriptSerializer json = new JavaScriptSerializer();
    private readonly Timer watchdog = new Timer();
    private readonly Dictionary<string, object> report = new Dictionary<string, object>();
    private bool canClose, askingToClose, navigationSucceeded, finished;
    private NativeSave pendingSave;
    private const string Origin = "https://malaz-editor.local";

    internal EditorWindow(bool isCheck, string checkZip)
    {
        check = isCheck;
        checkZipPath = checkZip;
        Text = "Malaz – Editor Darúdžhistánu";
        ClientSize = new Size(1480, 900);
        MinimumSize = new Size(1050, 700);
        StartPosition = FormStartPosition.CenterScreen;
        BackColor = Color.FromArgb(22, 35, 42);
        web.Dock = DockStyle.Fill;
        web.DefaultBackgroundColor = BackColor;
        Controls.Add(web);
        if (check) { ShowInTaskbar = false; Opacity = 0; }
        Shown += async delegate { await StartEditor(); };
        FormClosing += ClosingEditor;
        FormClosed += delegate { watchdog.Dispose(); AbortSave(); web.Dispose(); };
        watchdog.Interval = checkZipPath == null ? 60000 : 180000;
        watchdog.Tick += delegate
        {
            if (check) FinishCheck(false, "Editor se v časovém limitu nevykreslil.");
            else { watchdog.Stop(); MessageBox.Show(this, "Načítání trvá déle než obvykle. Počkej prosím, případně aplikaci znovu spusť.", "Malaz Editor"); }
        };
    }

    private async Task StartEditor()
    {
        watchdog.Start();
        try
        {
            string content = Path.Combine(root, "app");
            if (!File.Exists(Path.Combine(content, "index.html")))
                throw new FileNotFoundException("Chybí složka app. Rozbal celý ZIP a spouštěj MalazEditor.exe z rozbalené složky.");
            string profile = check ? Path.Combine(root, "diagnostics-profile") :
                Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "MalazEditor", "Profile");
            Directory.CreateDirectory(profile);
            var environment = await CoreWebView2Environment.CreateAsync(null, profile, new CoreWebView2EnvironmentOptions { Language = "cs-CZ" });
            await web.EnsureCoreWebView2Async(environment);
            report["runtime"] = environment.BrowserVersionString;
            report["origin"] = Origin;
            web.CoreWebView2.SetVirtualHostNameToFolderMapping("malaz-editor.local", content, CoreWebView2HostResourceAccessKind.DenyCors);
            web.CoreWebView2.Settings.IsStatusBarEnabled = false;
            web.CoreWebView2.Settings.AreDefaultContextMenusEnabled = false;
            web.CoreWebView2.Settings.AreDevToolsEnabled = true;
            web.CoreWebView2.NavigationStarting += delegate(object sender, CoreWebView2NavigationStartingEventArgs e)
            {
                Uri target;
                if (!Uri.TryCreate(e.Uri, UriKind.Absolute, out target) || target.Scheme != "https" || target.Host != "malaz-editor.local") e.Cancel = true;
            };
            web.CoreWebView2.NewWindowRequested += delegate(object sender, CoreWebView2NewWindowRequestedEventArgs e) { e.Handled = true; };
            web.CoreWebView2.NavigationCompleted += delegate(object sender, CoreWebView2NavigationCompletedEventArgs e)
            {
                navigationSucceeded = e.IsSuccess;
                report["navigationSucceeded"] = e.IsSuccess;
                if (!e.IsSuccess && check) FinishCheck(false, "Navigation: " + e.WebErrorStatus);
            };
            web.CoreWebView2.WebMessageReceived += MessageReceived;
            if (checkZipPath != null)
            {
                if (!File.Exists(checkZipPath)) throw new FileNotFoundException("Testovací ZIP nenalezen.", checkZipPath);
                // Expose only this explicitly supplied file, never its parent directory.
                web.CoreWebView2.AddWebResourceRequestedFilter("https://malaz-import-check.local/model.zip", CoreWebView2WebResourceContext.All);
                web.CoreWebView2.AddWebResourceRequestedFilter("https://malaz-import-check.local/project.malaz", CoreWebView2WebResourceContext.All);
                web.CoreWebView2.WebResourceRequested += delegate(object sender, CoreWebView2WebResourceRequestedEventArgs e)
                {
                    string requested = e.Request.Uri == "https://malaz-import-check.local/model.zip" ? checkZipPath :
                        e.Request.Uri == "https://malaz-import-check.local/project.malaz" ? Path.Combine(root, "native-check-project.malaz") : null;
                    if (requested != null)
                        e.Response = web.CoreWebView2.Environment.CreateWebResourceResponse(
                            File.Open(requested, FileMode.Open, FileAccess.Read, FileShare.Read), 200, "OK", "Content-Type: application/octet-stream\r\nAccess-Control-Allow-Origin: " + Origin);
                };
            }
            
            web.CoreWebView2.ProcessFailed += delegate(object sender, CoreWebView2ProcessFailedEventArgs e)
            {
                if (check) FinishCheck(false, "WebView2: " + e.ProcessFailedKind);
            };
            await web.CoreWebView2.AddScriptToExecuteOnDocumentCreatedAsync(@"
                window.addEventListener('error', e => window.chrome.webview.postMessage({type:'editor-error',message:e.message||'JavaScript error'}));
                window.addEventListener('unhandledrejection', e => window.chrome.webview.postMessage({type:'editor-error',message:String(e.reason)}));
            ");
            web.CoreWebView2.Navigate(Origin + "/index.html" + (check ? "?diagnostics=1" + (checkZipPath != null ? "&zip-check=1" : "") : ""));
        }
        catch (WebView2RuntimeNotFoundException)
        {
            const string text = "Na tomto počítači chybí Microsoft Edge WebView2 Runtime.\nStáhni Evergreen Runtime pro Windows x64 z:\nhttps://developer.microsoft.com/microsoft-edge/webview2/\n\nNa počítači, pro který byla aplikace připravena, byl runtime nalezen.";
            if (check) FinishCheck(false, text);
            else { watchdog.Stop(); MessageBox.Show(this, text, "Chybí WebView2", MessageBoxButtons.OK, MessageBoxIcon.Information); canClose = true; Close(); }
        }
        catch (Exception ex)
        {
            if (check) FinishCheck(false, ex.ToString());
            else { watchdog.Stop(); MessageBox.Show(this, "Editor se nepodařilo načíst.\n\n" + ex.Message, "Malaz Editor", MessageBoxButtons.OK, MessageBoxIcon.Error); canClose = true; Close(); }
        }
    }

    private void MessageReceived(object sender, CoreWebView2WebMessageReceivedEventArgs e)
    {
        if (!e.Source.StartsWith(Origin + "/", StringComparison.Ordinal)) return;
        try
        {
            var message = json.Deserialize<Dictionary<string, object>>(e.WebMessageAsJson);
            object type;
            if (!message.TryGetValue("type", out type)) return;
            if (((string)type).StartsWith("file-", StringComparison.Ordinal)) { BeginInvoke(new Action(delegate { HandleFileMessage(message); })); return; }
            if ((string)type == "editor-ready")
            {
                if (!check) watchdog.Stop();
                foreach (var item in message) report[item.Key] = item.Value;
                if (check && (!navigationSucceeded || Convert.ToInt32(message["objects"]) != 6355 ||
                    Convert.ToInt32(message["triangles"]) <= 0 || Convert.ToInt32(message["assets"]) < 53)) FinishCheck(false, "Neúplně načtená scéna.");
            }
            else if ((string)type == "editor-zip-checked" && check)
            {
                foreach (var item in message) report[item.Key] = item.Value;
                if (!Convert.ToBoolean(message["zipImported"]) || !Convert.ToBoolean(message["zipUndoRedo"]))
                    FinishCheck(false, "Import ZIP nebo jeho historie selhaly.");
            }
            else if ((string)type == "editor-io-checked" && check)
            {
                string savedPath = Path.Combine(root, "native-check-project.malaz");
                bool saved = Convert.ToBoolean(message["saved"]) && File.Exists(savedPath);
                report["projectSaved"] = saved;
                report["projectBytes"] = saved ? new FileInfo(savedPath).Length : 0;
                report["unsavedAfterSave"] = message["dirty"];
                bool zipOK = checkZipPath == null || (report.ContainsKey("zipImported") && Convert.ToBoolean(report["zipImported"]));
                if (checkZipPath != null) { report["projectReloaded"] = message["projectReloaded"]; zipOK = zipOK && Convert.ToBoolean(message["projectReloaded"]); }
                FinishCheck(saved && !Convert.ToBoolean(message["dirty"]) && report.ContainsKey("objects") && zipOK, saved ? null : "Uložení projektu neproběhlo.");
            }
            else if ((string)type == "editor-error" && check) FinishCheck(false, Convert.ToString(message["message"]));
        }
        catch (Exception ex) { if (check) FinishCheck(false, ex.Message); }
    }

    private void FinishCheck(bool success, string error)
    {
        if (finished) return;
        finished = true; watchdog.Stop();
        report["success"] = success;
        report["checkedAt"] = DateTime.UtcNow.ToString("o");
        if (error != null) report["error"] = error;
        File.WriteAllText(Path.Combine(root, "native-check.json"), json.Serialize(report));
        Environment.ExitCode = success ? 0 : 1;
        canClose = true;
        BeginInvoke(new Action(Close));
    }

    private sealed class NativeSave
    {
        internal string Id, Target, Temporary;
        internal long Expected, Written;
        internal FileStream Stream;
    }

    private void ReplyFile(object message)
    {
        web.CoreWebView2.PostWebMessageAsJson(json.Serialize(message));
    }

    private void AbortSave()
    {
        if (pendingSave == null) return;
        try { if (pendingSave.Stream != null) pendingSave.Stream.Dispose(); }
        finally
        {
            try { if (File.Exists(pendingSave.Temporary)) File.Delete(pendingSave.Temporary); }
            catch (IOException) { }
            pendingSave = null;
        }
    }

    private void HandleFileMessage(Dictionary<string, object> message)
    {
        string id = Convert.ToString(message["id"]);
        string type = Convert.ToString(message["type"]);
        try
        {
            if (type == "file-begin")
            {
                if (pendingSave != null) throw new InvalidOperationException("Předchozí ukládání ještě probíhá.");
                long size = Convert.ToInt64(message["size"]);
                if (size < 0 || size > 750L * 1024 * 1024) throw new InvalidOperationException("Soubor překračuje limit 750 MB.");
                string suggested = Path.GetFileName(Convert.ToString(message["name"]));
                string extension = Path.GetExtension(suggested).ToLowerInvariant();
                if (extension != ".malaz" && extension != ".glb") throw new InvalidOperationException("Nepodporovaný formát exportu.");
                string target;
                if (check) target = Path.Combine(root, "native-check-project.malaz");
                else using (var dialog = new SaveFileDialog())
                {
                    dialog.Title = extension == ".malaz" ? "Uložit projekt Malaz" : "Exportovat model GLB";
                    dialog.FileName = suggested;
                    dialog.Filter = extension == ".malaz" ? "Projekt Malaz (*.malaz)|*.malaz" : "Model GLB (*.glb)|*.glb";
                    dialog.DefaultExt = extension.Substring(1);
                    dialog.AddExtension = true;
                    dialog.OverwritePrompt = true;
                    if (dialog.ShowDialog(this) != DialogResult.OK) { ReplyFile(new { type = "file-cancelled", id = id }); return; }
                    target = dialog.FileName;
                }
                string temporary = Path.Combine(Path.GetDirectoryName(target), ".malaz-save-" + Guid.NewGuid().ToString("N") + ".tmp");
                var stream = new FileStream(temporary, FileMode.CreateNew, FileAccess.Write, FileShare.None);
                pendingSave = new NativeSave { Id = id, Target = target, Temporary = temporary, Expected = size, Stream = stream };
                ReplyFile(new { type = "file-ready", id = id });
                return;
            }
            if (pendingSave == null || pendingSave.Id != id) throw new InvalidOperationException("Ukládání již není aktivní.");
            if (type == "file-abort") { AbortSave(); return; }
            if (type == "file-chunk")
            {
                long offset = Convert.ToInt64(message["offset"]);
                if (offset != pendingSave.Written) throw new InvalidOperationException("Nesouhlasí pořadí částí souboru.");
                string encoded = Convert.ToString(message["data"]);
                if (encoded.Length > 400000) throw new InvalidOperationException("Část souboru je příliš velká.");
                byte[] bytes = Convert.FromBase64String(encoded);
                if (pendingSave.Written + bytes.Length > pendingSave.Expected) throw new InvalidOperationException("Přeneseno více dat než bylo ohlášeno.");
                pendingSave.Stream.Write(bytes, 0, bytes.Length);
                pendingSave.Written += bytes.Length;
                ReplyFile(new { type = "file-ack", id = id, received = pendingSave.Written });
                return;
            }
            if (type == "file-finish")
            {
                if (pendingSave.Written != pendingSave.Expected) throw new InvalidOperationException("Soubor není úplný.");
                pendingSave.Stream.Flush(true);
                pendingSave.Stream.Dispose();
                pendingSave.Stream = null;
                if (File.Exists(pendingSave.Target)) File.Replace(pendingSave.Temporary, pendingSave.Target, null);
                else File.Move(pendingSave.Temporary, pendingSave.Target);
                long written = pendingSave.Written;
                pendingSave = null;
                ReplyFile(new { type = "file-complete", id = id, bytes = written });
                return;
            }
            throw new InvalidOperationException("Neznámý krok ukládání.");
        }
        catch (Exception ex)
        {
            if (pendingSave != null && pendingSave.Id == id) AbortSave();
            ReplyFile(new { type = "file-error", id = id, message = ex.Message });
        }
    }

    private async void ClosingEditor(object sender, FormClosingEventArgs e)
    {
        if (canClose || check || web.CoreWebView2 == null) return;
        e.Cancel = true;
        if (askingToClose) return;
        askingToClose = true;
        try
        {
            string result = await web.CoreWebView2.ExecuteScriptAsync("Boolean(window.malazDesktop && window.malazDesktop.isDirty())");
            if (result == "true" && MessageBox.Show(this, "V projektu jsou neuložené změny.\nOpravdu zavřít editor bez uložení do souboru?", "Zavřít editor?", MessageBoxButtons.YesNo, MessageBoxIcon.Question) != DialogResult.Yes) return;
            canClose = true; Close();
        }
        finally { askingToClose = false; }
    }
}
