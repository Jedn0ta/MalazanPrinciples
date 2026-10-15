# ULT-10 semantic validator/golden set — batch 03

| Fixture | Expected disposition | Protected failure |
|---|---|---|
| `strings_alias_fiddler` | alias/state marker, not separate person | duplicate entity |
| `captain_strings` | book-gated role/alias context | title/person confusion |
| `bonehunters_unit` | collective organization/unit | collective/person confusion |
| `bridgeburners_dead_roster` | named collective state, not one ghost | collective/person confusion |
| `high_mage_title` | title/capability label | title/person confusion |
| `toblakai_people` | people/culture entity | person/people collapse |
| `karsa_toblakai` | character linked to people | alias duplication |
| `kruppe_voice` | character-specific register | culture-wide voice overreach |
| `last_free_city` | place/political descriptor | common-word entity false positive |
| `cabal` | organization/collective | person alias false positive |

Negative assertions require one canonical entity per identity and preserve collective/person separation.
