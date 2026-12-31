# DoggoAI

[Aplikacja w Azure](https://doggo-ai-app.proudplant-89bfef0a.italynorth.azurecontainerapps.io/)

Aplikacja korzysta z mechanizmu skalowania do zera (scale to zero). Po dłuższym okresie bezczynności pierwsze uruchomienie może potrwać dłużej (cold start).

Aplikacja rozpoznaje rasę psa na podstawie zdjęcia w formacie JPG, PNG lub WebP. Po wgraniu zdjęcia i kliknięciu „Rozpoznaj rasę” wyświetla najbardziej prawdopodobną rasę i wynik modelu w procentach.

Interfejs powstał w Streamlit. Aplikacja korzysta z bibliotek PyTorch i Transformers oraz gotowego [modelu ViT z Hugging Face](https://huggingface.co/wesleyacheng/dog-breeds-multiclass-image-classification-with-vit). Model wskazuje jedną ze 120 ras, również w przypadku mieszańców.

## Alternatywny dostęp do aplikacji - Uruchomienie lokalne

Polecenia należy wykonać w głównym katalogu sklonowanego repozytorium DoggoAI. Do wyboru są dwa sposoby uruchomienia.

### Docker

```bash
docker build -t doggoai .
docker run --rm -p 127.0.0.1:8501:8501 doggoai
```

Docker pobiera model podczas budowania obrazu. Po uruchomieniu kontenera aplikacja jest dostępna pod adresem <http://127.0.0.1:8501>.

### Python i uv

Projekt korzysta z Pythona 3.14 i [uv](https://docs.astral.sh/uv/getting-started/installation/). Przed pierwszym uruchomieniem należy zainstalować zależności i pobrać model do katalogu `src/model`.

```bash
uv sync --locked
uv run --locked hf download wesleyacheng/dog-breeds-multiclass-image-classification-with-vit config.json preprocessor_config.json model.safetensors --revision 160ee8611d7974c550bbaaa108378fbe8be9ef9c --local-dir src/model
```

Uruchomienie aplikacji

```bash
uv run --locked streamlit run src/projekt/main.py
```

Adres lokalny to <http://localhost:8501>.

## Wdrożenie na Azure

Po każdym pushu na branch `main` GitHub Actions buduje obraz Dockera, wysyła go do Azure Container Registry i wdraża nową wersję aplikacji w Azure Container Apps.

Nie został zaimplementowany Terraform.

## Autorzy

Kamil ([@Beoumunt](https://github.com/Beoumunt)) i Marek Kowalczyk ([@MareKowalczyk](https://github.com/MareKowalczyk))

Marek Kowalczyk s30514
Kamil Matusik s31871
