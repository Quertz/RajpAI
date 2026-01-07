# Přispívání do RejpAI

Děkujeme za váš zájem přispět do projektu RejpAI! 🎉

## Jak přispět

### Hlášení bugů

Před vytvořením issue zkontrolujte, zda již podobný problém nebyl hlášen. Pokud ne, vytvořte nový issue s:

- Popisem problému
- Kroky k reprodukci
- Očekávané chování
- Aktuální chování
- Screenshots (pokud je to relevantní)
- Verze systému a prohlížeče

### Návrhy nových funkcí

Máte nápad na novou funkci? Skvělé! Vytvořte issue s:

- Popisem funkce
- Use case - proč je funkce potřebná
- Návrhem implementace (nepovinné)

### Pull Requests

1. Forkněte repozitář
2. Vytvořte novou branch (`git checkout -b feature/amazing-feature`)
3. Commitněte změny (`git commit -m 'Add some amazing feature'`)
4. Pushněte do branch (`git push origin feature/amazing-feature`)
5. Otevřete Pull Request

### Kódovací standardy

**Python:**
- Použijte PEP 8
- Dokumentujte funkce pomocí docstrings
- Přidávejte type hints kde je to možné

**JavaScript/React:**
- Použijte ESLint a Prettier
- Komponenty v PascalCase
- Funkce v camelCase

**Commity:**
- Jasné a popisné commit messages
- Formát: `type: subject` (např. `feat: add campaign analytics`)
- Typy: feat, fix, docs, style, refactor, test, chore

## Development Setup

Viz README.md sekce "Vývoj"

## Testování

Před odesláním PR prosím otestujte:

1. Backend unit testy
2. Frontend komponenty
3. E2E workflow
4. Docker build

## Licence

Přispěním souhlasíte s licencí MIT.
