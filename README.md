# Prompt Engineering GenAI App: Azure adaptation

Source: https://github.com/mannankb-lang/prompt-eng-genaiapp (Flask front end and AWS Lambda backend).

This is a **functional Azure adaptation** of the original Flask app's `/`, `/send_message`, and `/clear_conversation` routes. The AWS API Gateway/Lambda/Bedrock integration is replaced by a direct Azure OpenAI call from Flask. The original UI assets and Lambda implementation are not copied into this package; a replacement chat UI is included. No Azure resources are provisioned.

## VS Code (Windows PowerShell)
1. Extract ZIP, open `prompt-eng-genaiapp-azure` in VS Code.
2. In the VS Code terminal:

```powershell
cd flaskapp
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item ..\.env.example .env
```

3. Edit `flaskapp/.env`: set your Azure OpenAI endpoint, key, deployed model name (e.g. `gpt-5`), compatible API version, and a strong random SECRET_KEY.
4. Run:

```powershell
.\.venv\Scripts\python.exe app.py
```

5. Browse http://127.0.0.1:5000 . If the model rejects Chat Completions or the API version, check your deployment's supported API and update accordingly.

## GitHub upload
Create an **empty** GitHub repository `prompt-eng-genaiapp-azure` in your `mannankb-lang` account. From the project ROOT in VS Code:

```powershell
git init
git add .
git commit -m "Convert Flask chat to Azure OpenAI"
git branch -M main
git remote add origin https://github.com/mannankb-lang/prompt-eng-genaiapp-azure.git
git push -u origin main
```

Do not commit `.env` or credentials. If Git isn't installed, use GitHub > Add file > Upload files, excluding `.env` and `.venv`.

## Deployment note
For Azure App Service, configure the same environment variables in App Service settings, set startup command to `gunicorn --chdir flaskapp app:app`, and install dependencies from `flaskapp/requirements.txt` in the build pipeline. Production deployment needs secure session configuration and Azure-managed secrets. This starter stores a limited chat history in Flask's signed client-side cookie; do not use it for confidential conversations.
