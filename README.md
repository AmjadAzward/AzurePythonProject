<div align="center">

![Azure Python Utility Service](assets/banner.svg)

[![Live on Vercel](https://img.shields.io/badge/Live_on-Vercel-101827?style=for-the-badge&logo=vercel)](https://azure-python-utility.vercel.app/)
![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Azure Functions](https://img.shields.io/badge/Azure_Functions-0078D4?style=for-the-badge)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=111111)

[Open the dashboard](https://azure-python-utility.vercel.app/) · [Check service health](https://azure-python-utility.vercel.app/api/health) · [Run locally](#run-locally)

</div>

## Dashboard

Enter a name to generate a time-based greeting. Add a city, language and interests to personalize the profile summary. Use **Save profile** to keep an entry, then review or delete it in **Profiles**.

![Dashboard showing a personalized greeting for Ava Silva in Colombo and her saved profile](assets/dashboard.png)

## Where profiles are saved

| Environment | Greetings and health | Profile storage |
| --- | --- | --- |
| [Live demo](https://azure-python-utility.vercel.app/) | Python functions on Vercel | This browser's local storage. Clearing site data removes saved profiles. |
| Local development | Azure Functions Core Tools | The local API reads and writes `data/profiles.json`. |

## Run locally

Install Python 3.11 or later and Azure Functions Core Tools v4. From the repository root on macOS or Linux, start the API.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
FUNCTIONS_WORKER_RUNTIME=python func start --port 7072
```

In a second terminal, start the dashboard and open [localhost:8000](http://localhost:8000).

```bash
python3 -m http.server 8000 --directory frontend
```

## Local API

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Check service status and UTC time |
| GET | `/api/info` | Read service metadata |
| GET, POST | `/api/http_trigger` | Generate a greeting and profile summary |
| GET, POST | `/api/profiles` | List profiles or create one |
| GET, PUT, DELETE | `/api/profile/{id}` | Read, update or delete a profile |

The live demo exposes only `GET /api/health` and `POST /api/http_trigger`. Both use the same Python handlers as the local app.
