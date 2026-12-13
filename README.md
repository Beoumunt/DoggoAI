# Rozpoznawanie rasy psa

Aplikacja Streamlit wykorzystująca model klasyfikacji ras psów:
https://huggingface.co/wesleyacheng/dog-breeds-multiclass-image-classification-with-vit

## Wymagania

- System operacyjny: Windows, macOS lub Linux
- `uv` do zarządzania środowiskiem i zależnościami
- Python 3.14 lub nowszy

Python nie musi być instalowany ręcznie - `uv` pobierze wersję określoną w `pyproject.toml`.

## Instalacja uv

### Windows (PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Zamknij i ponownie otwórz terminal, a następnie sprawdź instalację:

```powershell
uv --version
```

### Linux i macOS

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Po instalacji uruchom ponownie terminal i sprawdź:

```bash
uv --version
```

## Instalacja projektu i wszystkich zależności

Otwórz terminal w katalogu zawierającym plik `pyproject.toml`, a następnie wykonaj:

```bash
uv sync --locked
```

Polecenie utworzy środowisko wirtualne `.venv` oraz zainstaluje wszystkie zależności zapisane w `uv.lock`.

## Uruchomienie aplikacji

```bash
uv run streamlit run src/projekt/main.py
```

Po uruchomieniu otwórz adres wyświetlony przez Streamlit, zazwyczaj `http://localhost:8501`.

Alternatywnie można uruchomić skonfigurowaną komendę:

```bash
uv run projekt
```
