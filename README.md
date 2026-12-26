# CloudChecker — Discord Username Checker

An asynchronous Discord username availability checker with a guided setup wizard, proxy rotation, an optional username generator, a live terminal dashboard, and Discord webhook notifications.

> **Discord only.** This release does not include checkers or generators for other platforms.
>
> This project is not affiliated with or endorsed by Discord. Availability results do not guarantee that a username can be registered. Discord may change its API or rate limits at any time; use the tool responsibly and follow Discord's terms.

Original project: [Cloudzik1337/DiscordUsernameChecker](https://github.com/Cloudzik1337/DiscordUsernameChecker). This standalone repository contains a cleaned, Discord-only edition and is not a GitHub fork.

## Features

- Discord username availability checks through an unauthenticated Discord endpoint
- Asynchronous HTTP engine built with `aiohttp`
- Guided four-step setup wizard
- Optional generation of random Discord usernames from 2 to 5 characters
- Custom username lists, with one username per line
- Proxy file input, manual input, optional public proxy collection, rotation, and cooldowns
- Proxyless mode with a configurable delay
- Adjustable concurrency and request timeouts
- Live progress and request statistics in a `rich` terminal dashboard
- Available usernames saved to `results/hits.txt`
- Optional batched Discord webhook notifications
- Local configuration and generated data excluded from Git by default

## Requirements

- Python 3.10 or newer
- Windows, macOS, or Linux
- A reliable internet connection

A Discord account token or password is **not** required. Webhook notifications are optional.

## Installation

### 1. Download the project

Clone the repository or download and extract its source code, then open a terminal in the project directory:

```bash
cd DiscordUsernameChecker
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Usage

### Windows launcher

Double-click `start.cmd` or run it from Command Prompt/PowerShell:

```powershell
.\start.cmd
```

On the first run, the launcher creates `.venv` and installs the dependencies automatically. It then starts the interactive wizard. You can also pass command-line options, for example `start.cmd --help` or `start.cmd --no-wizard`.

### Manual start

Start the interactive setup wizard:

```bash
python checker.py
```

The wizard asks for:

1. **Proxies** — load a file, paste proxies, collect public proxies, or use no proxies.
2. **Usernames** — load a text file or generate Discord usernames.
3. **Speed** — configure concurrency and timeouts.
4. **Webhook** — optionally send available usernames to a Discord webhook.

Available command-line options:

```text
-d, --debug       Enable request and error diagnostics
-n, --no-wizard   Reuse the saved configuration and input files
--version         Show the installed version
-h, --help        Show command-line help
```

After the first configured run, you can skip the wizard:

```bash
python checker.py --no-wizard
```

On macOS and Linux, the included launcher can also be used after setting up `.venv`:

```bash
chmod +x run.sh
./run.sh
```

## Username Files

Use UTF-8 text files with one username per line. Empty lines are ignored.

The default input file is:

```text
data/names_to_check.txt
```

The generator can create up to 50,000 random candidates. Generated names overwrite the default generated-name file, so copy any input you want to keep to a separate location first.

Available usernames are appended to:

```text
results/hits.txt
```

## Proxy Configuration

The wizard accepts these forms:

```text
host:port
http://host:port
http://username:password@host:port
```

Proxy credentials and addresses are local configuration data. Never commit a real proxy list or share it publicly unless you intend to disclose those credentials.

Public proxies are often slow, unreliable, or operated by unknown parties. Do not route sensitive traffic through proxies you do not trust. Proxyless mode avoids third-party proxies but uses one worker and a delay to reduce rate limiting.

## Configuration and Privacy

Runtime settings are stored in `data/config.json`. A sanitized example is provided in `data/config.example.json`; no real credentials are included.

The following local files are excluded by `.gitignore`:

- `data/config.json`, including an optional webhook URL
- `data/proxies.txt` and proxy backups
- `data/names_to_check.txt`
- `results/*.txt`
- `logs/*.txt`
- `.env` files, private keys, virtual environments, and Python caches

A Discord webhook URL is a secret: anyone who has it can send messages to that webhook. If a webhook URL is ever exposed, regenerate or delete it in Discord. Review ignored files before publishing any repository or archive.

## Tests

The tests use fake HTTP responses and do not contact Discord:

```bash
python -m unittest discover -s tests -v
```

## Project Structure

```text
checker.py                 Application entry point and worker runner
config.py                  Settings, validation, constants, and statistics
engine.py                  Discord checks, retries, and webhook delivery
proxy.py                   Proxy formatting, rotation, scoring, and validation
ui.py                      Terminal dashboard and summaries
wizard.py                  Interactive setup and username generator
requirements.txt           Python dependencies
start.cmd                  Windows launcher with automatic setup
run.sh                     macOS and Linux launcher
data/config.example.json   Sanitized configuration example
tests/test_checker.py      Offline unit tests
```

## Troubleshooting

- **Frequent HTTP 429 responses:** reduce concurrency, increase delays or timeouts, and avoid repeated proxyless requests.
- **Proxy failures:** verify each proxy's protocol, address, port, and credentials. Public proxy lists commonly contain dead entries.
- **No usernames loaded:** provide a non-empty UTF-8 file with one username per line or use the generator.
- **Dependencies do not import:** activate the virtual environment and reinstall `requirements.txt` with the same Python interpreter used to run the program.
- **Unexpected API responses:** Discord's unauthenticated endpoint or response format may have changed. Update the checker before relying on its results.

---

# CloudChecker — проверка ников Discord

Асинхронная программа для проверки доступности ников Discord с мастером настройки, ротацией прокси, генератором ников, живой статистикой в терминале и необязательными уведомлениями через Discord webhook.

> **Только Discord.** В этой версии нет проверки или генерации ников для других платформ.
>
> Проект не связан с Discord и не одобрен Discord. Результат проверки не гарантирует, что ник получится зарегистрировать. Discord может изменить API или ограничения запросов в любой момент; используйте программу ответственно и соблюдайте правила Discord.

Исходный проект: [Cloudzik1337/DiscordUsernameChecker](https://github.com/Cloudzik1337/DiscordUsernameChecker). Этот отдельный репозиторий содержит очищенную версию только для Discord и не является форком на GitHub.

## Возможности

- Проверка доступности ников Discord через endpoint, не требующий авторизации
- Асинхронный HTTP-движок на `aiohttp`
- Пошаговый мастер настройки из четырёх этапов
- Генерация случайных ников Discord длиной от 2 до 5 символов
- Загрузка собственных списков ников — по одному нику в строке
- Загрузка прокси из файла, ручной ввод, сбор публичных прокси, ротация и временная блокировка нерабочих адресов
- Режим без прокси с настраиваемой задержкой
- Настройка количества workers и времени ожидания запросов
- Отображение прогресса и статистики запросов через `rich`
- Сохранение доступных ников в `results/hits.txt`
- Пакетная отправка уведомлений в Discord webhook по желанию
- Исключение локальной конфигурации и созданных данных из Git по умолчанию

## Требования

- Python 3.10 или новее
- Windows, macOS или Linux
- Стабильное подключение к интернету

Токен или пароль аккаунта Discord **не требуется**. Уведомления через webhook необязательны.

## Установка

### 1. Скачайте проект

Клонируйте репозиторий или скачайте и распакуйте исходный код, затем откройте терминал в папке проекта:

```bash
cd DiscordUsernameChecker
```

### 2. Создайте и активируйте виртуальное окружение

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Установите зависимости

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Использование

### Запуск в Windows

Дважды щёлкните по `start.cmd` или запустите его из командной строки/PowerShell:

```powershell
.\start.cmd
```

При первом запуске скрипт автоматически создаст `.venv` и установит зависимости, после чего откроет интерактивный мастер. Можно также передавать параметры командной строки, например `start.cmd --help` или `start.cmd --no-wizard`.

### Ручной запуск

Запустите интерактивный мастер настройки:

```bash
python checker.py
```

Мастер последовательно предложит настроить:

1. **Прокси** — загрузить файл, вставить адреса вручную, собрать публичные прокси или работать без них.
2. **Ники** — загрузить текстовый файл или сгенерировать ники Discord.
3. **Скорость** — задать параллелизм и время ожидания запросов.
4. **Webhook** — по желанию отправлять доступные ники в Discord webhook.

Доступные параметры командной строки:

```text
-d, --debug       Включить диагностику запросов и ошибок
-n, --no-wizard   Использовать сохранённую конфигурацию и входные файлы
--version         Показать установленную версию
-h, --help        Показать справку по командной строке
```

После первой настройки мастер можно пропустить:

```bash
python checker.py --no-wizard
```

В macOS и Linux после настройки `.venv` также можно использовать встроенный launcher:

```bash
chmod +x run.sh
./run.sh
```

## Файлы с никами

Используйте текстовые файлы в UTF-8 с одним ником в строке. Пустые строки игнорируются.

Входной файл по умолчанию:

```text
data/names_to_check.txt
```

Генератор может создать до 50 000 случайных кандидатов. Сгенерированные ники перезаписывают стандартный файл генератора, поэтому заранее скопируйте в другое место любые входные данные, которые нужно сохранить.

Доступные ники добавляются в файл:

```text
results/hits.txt
```

## Настройка прокси

Мастер принимает следующие форматы:

```text
host:port
http://host:port
http://username:password@host:port
```

Адреса и учётные данные прокси являются локальными конфиденциальными данными. Не добавляйте реальный список прокси в Git и не публикуйте его, если не собираетесь раскрывать эти учётные данные.

Публичные прокси часто медленные, нестабильные и принадлежат неизвестным лицам. Не передавайте конфиденциальный трафик через прокси, которым не доверяете. Режим без прокси не использует сторонние серверы, но работает с одним worker и задержкой для снижения частоты ограничений.

## Конфигурация и конфиденциальность

Настройки сохраняются в `data/config.json`. Безопасный пример без реальных учётных данных находится в `data/config.example.json`.

Следующие локальные файлы исключены через `.gitignore`:

- `data/config.json`, включая необязательный webhook URL
- `data/proxies.txt` и резервные копии списков прокси
- `data/names_to_check.txt`
- `results/*.txt`
- `logs/*.txt`
- `.env`, закрытые ключи, виртуальные окружения и кэши Python

Discord webhook URL является секретом: любой, кто его знает, может отправлять сообщения через этот webhook. Если адрес был раскрыт, создайте новый webhook или удалите старый в Discord. Перед публикацией репозитория или архива проверьте также игнорируемые файлы.

## Тесты

Тесты используют поддельные HTTP-ответы и не обращаются к Discord:

```bash
python -m unittest discover -s tests -v
```

## Структура проекта

```text
checker.py                 Точка входа и запуск workers
config.py                  Настройки, проверка ников, константы и статистика
engine.py                  Проверка Discord, повторные запросы и webhook
proxy.py                   Форматирование, ротация и проверка прокси
ui.py                      Интерфейс терминала и итоговая статистика
wizard.py                  Мастер настройки и генератор ников
requirements.txt           Зависимости Python
start.cmd                  Запуск в Windows с автоматической настройкой
run.sh                     Запуск в macOS и Linux
data/config.example.json   Очищенный пример конфигурации
tests/test_checker.py      Автономные unit-тесты
```

## Решение проблем

- **Частые ответы HTTP 429:** уменьшите параллелизм, увеличьте задержки или время ожидания и не отправляйте повторные запросы без прокси слишком часто.
- **Ошибки прокси:** проверьте протокол, адрес, порт и учётные данные. Списки публичных прокси часто содержат нерабочие адреса.
- **Ники не загружаются:** передайте непустой UTF-8 файл с одним ником в строке или используйте генератор.
- **Зависимости не импортируются:** активируйте виртуальное окружение и заново установите `requirements.txt` тем же интерпретатором Python, которым запускаете программу.
- **Неожиданные ответы API:** Discord мог изменить endpoint или формат ответа. Обновите программу, прежде чем полагаться на результаты проверки.
