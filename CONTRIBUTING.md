# Bijdragen

## Workflow

1. Maak een gerichte branch vanaf `main`.
2. Werk code, tests en documentatie samen bij.
3. Draai `./scripts/verify.sh` (of `make verify`).
4. Review het diff tegen [de Definition of Done](docs/quality/DEFINITION_OF_DONE.md).
5. Open een pull request met de onderstaande inhoud.

## Architectuurregels

- Django-modulaire monoliet; bedrijfslogica staat in `apps/<domein>/services/`, niet in views, templates of tasks.
- Tasks orkestreren, services beslissen. Bronadapters leveren een `ExtractionResult` en schrijven niet naar de database.
- Alle externe data (HTML, e-mail, modeloutput) is onbetrouwbaar en wordt gesanitized vóór rendering.
- Iedere netwerk-URL passeert bronbeleid en SSRF-validatie, ook na redirects.
- Harde regels zijn deterministisch en gaan altijd vóór AI-analyse.
- UI-copy is Nederlands; code-identifiers en technische docstrings mogen Engels zijn.

## Commitstijl

Gebruik kleine, beschrijvende commits, bijvoorbeeld:

```text
feat(sources): add robots policy cache
fix(scoring): preserve hard exclusion evidence
 test(email): cover duplicate Message-ID imports
 docs(unraid): document restore drill
```

## Pull-requestinhoud

Vermeld:

- gekoppelde requirement- of acceptatie-ID's;
- gedrag vóór/na;
- database- of configuratiewijzigingen;
- security/privacy-impact;
- uitgevoerde tests;
- screenshots bij zichtbare UI-wijzigingen;
- rollbackpad.

## Verboden bijdragen

- bots die inloggen op denylistplatformen;
- CAPTCHA- of rate-limitomzeiling;
- scraping zonder bronbeleid;
- automatisch solliciteren;
- echte credentials of persoonlijke mailboxdata;
- AI-beslissingen die harde regels overschrijven;
- tests die standaard live vacatureplatformen benaderen.
