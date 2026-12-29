---
name: moneyprinterturbo-video
description: 使用 MoneyPrinterTurbo 从选题、文案或脚本制作短视频，配置素材与配音、排查生成问题并检查 MP4。用户明确要求 MoneyPrinterTurbo、短视频印钞机或该工具的制作流程时使用。
metadata:
  author: "harry0703@hotmail.com"
  version: "1.3.2"
  upstream: "https://github.com/harry0703/MoneyPrinterTurbo"
---

# MoneyPrinterTurbo

先核实 uv 已就绪。使用官方 mpt_agent.py，工作目录为本技能目录，生成任务和配置应存放在技能仓库之外。制作前区分脚本策划和实际成片。仅做策划时无需启动环境。实际生成可能下载完整项目并使用模型、配音与素材服务，先核实用户所选来源与额度，不发送未获授权的素材，不默认消耗付费额度。缺少凭据时指引用户在本机配置，避免在聊天、版本库或输出中记录密钥。

~~~powershell
$py = (Get-Command python -CommandType Application).Source
& $py -B mpt_agent.py --help
~~~

需要生成时使用 & $py -B mpt_agent.py --root $app --subject $topic，其中 $topic 为确认的主题，$app 为已有项目目录或项目内专用的新目录的绝对路径。首次运行会下载项目，后续由 uv 处理依赖。服务未配置时可以先整理分镜、字幕和素材需求。长任务等待同一进程完成，避免重复提交。完成后按 VIDEO_FILE 检查真实文件与音视频轨，报告实际保存位置。配置和日志根据所选 --root 及 MPT_HOME 定位。

## Exit Handling

### Exit code 0: deliver the result

Successful output has this form:

```text
MPT_RESULT
VIDEO_FILE=<absolute path>/final-1.mp4
TASK_DIR=<absolute path>/storage/tasks/<task_id>
LOG_FILE=<absolute path>/run-<task_id>.log
RESULT_FILE=<absolute path>/latest-result.json
```

`mpt_agent.py` emits `VIDEO_FILE` only after confirming that the file exists and is non-empty. Do not run another `ls`, `stat`, or file validation command.

If the terminal reports `exitCode=0` but truncates the output or returns a history-file reference without `MPT_RESULT`, do not infer failure and do not inspect old logs. Read this file once:

```text
<runtime_root>/.agent-logs/moneyprinterturbo-video/latest-result.json
```

Treat `status=completed` as success. Return only the absolute video path and a concise description, for example:

```text
The video is ready.
Topic: ...
Video file: /absolute/path/to/final-1.mp4
Summary: Chinese portrait video with voice-over, subtitles, and background music.
```

### Exit code 10: request credentials once

`MPT_NEEDS_INPUT` includes only the required fields, recommended LLM providers and signup links, custom OpenAI-compatible requirements, and material-provider signup links. Guide local setup only for missing fields. Keep secrets out of chat.

After the user responds, rerun the same foreground command with only the required environment variables:

```text
MPT_LLM_PROVIDER
MPT_LLM_API_KEY
MPT_LLM_BASE_URL
MPT_LLM_MODEL_NAME
MPT_PEXELS_API_KEY
MPT_VOLCENGINE_ARK_API_KEY
MPT_OFOX_API_KEY
MPT_METASO_MINIMAX_API_KEY
MPT_MUAPI_API_KEY
MPT_USEAPI_TOKEN
MPT_INFISTAR_VIDEO_API_KEY
MPT_MODELFLARE_VIDEO_API_KEY
MPT_HIAPI_VIDEO_API_KEY
MPT_JALAPENO_VIDEO_API_KEY
```

When `SEEDANCE_CHARGE_CONFIRMATION_REQUIRED` is present, explain that every
generated Seedance clip creates a paid Ark task. Only after the user explicitly
confirms, rerun with `--confirm-seedance-charge`; never add this flag silently.

When `WAVESPEED_CHARGE_CONFIRMATION_REQUIRED` is present, explain that every
generated WaveSpeed clip is billed per request by WaveSpeed. Only after the user
explicitly confirms, rerun with `--confirm-wavespeed-charge`; never add this
flag silently.

When `OFOX_CHARGE_CONFIRMATION_REQUIRED` is present, explain that every
generated OFox clip creates a paid task. Only after the user explicitly
confirms, rerun with `--confirm-ofox-charge`; never add this flag silently.

When `METASO_MINIMAX_CHARGE_CONFIRMATION_REQUIRED` is present, explain that
every generated MiniMax H3 clip creates a paid Metaso task. Only after the user
explicitly confirms, rerun with `--confirm-metaso-minimax-charge`; never add
this flag silently.

When `MUAPI_CHARGE_CONFIRMATION_REQUIRED` is present, explain that every
generated MuAPI clip creates a paid task. Only after the user explicitly
confirms, rerun with `--confirm-muapi-charge`; never add this flag silently.

When `USEAPI_CHARGE_CONFIRMATION_REQUIRED` is present, explain that every
generated useapi.net clip spends credits on the user's own Google AI plan,
Kling AI account or Dreamina account connected to useapi.net. Only after the
user explicitly confirms, rerun with `--confirm-useapi-charge`; never add this
flag silently.
The `useapi_image` source uses the same `MPT_USEAPI_TOKEN`. Nano Banana images
need no confirmation flag; a Kling image model (`useapi_image_model` starting
with `kling-`) spends Kling credits and needs `--confirm-useapi-charge`, asked
for the same way.

When `INFISTAR_CHARGE_CONFIRMATION_REQUIRED` is present, explain that every
generated Infistar clip creates a paid task. Only after the user explicitly
confirms, rerun with `--confirm-infistar-charge`; never add this flag silently.
Use the dedicated video key, separate from the Infistar LLM key.

When `MODELFLARE_CHARGE_CONFIRMATION_REQUIRED` is present, explain that each
Modelflare clip creates a paid task. Use `--confirm-modelflare-charge` after the
user confirms. A media-capable video key takes priority over the Modelflare LLM key.

For `--video-source hiapi`, use `--confirm-hiapi-charge` once the user confirms
the generation charges. The video key falls back to `HIAPI_VIDEO_API_KEY` and
then to the configured HiAPI LLM key. [HiAPI video models](https://hiapi.ai/en/models?type=video)

When `JALAPENO_CHARGE_CONFIRMATION_REQUIRED` is present, explain that every
generated Jalapeno Cloud clip creates a paid task. After the user confirms,
rerun with `--confirm-jalapeno-charge`. An empty video key reuses the
configured Jalapeno Cloud LLM key; a dedicated video key takes priority.

### Exit code 1: repair or report

Use `MPT_ERROR` and `LOG_FILE` to repair a recoverable problem and retry once. Ask the user only if the repair requires a new API key. If the retry fails, report the failed stage, a short error, and the log path.

A terminal-tool path validation error is not a video-generation failure because the helper did not start. Correct the working directory and retry the relative command once. Never ask the user to copy `mpt_agent.py`, run commands manually, or confirm whether the agent should continue.

## Configuration and Background Fallback

The helper may read the complete local `config.toml` to reuse existing settings, but it must never print its contents. It reuses a working LLM provider automatically and validates configured Pexels keys through the authenticated My Collections endpoint before generation.

Use background mode only if the agent platform cannot wait for a foreground process. Wait for the platform's process-completion notification without polling, then read `latest-result.json` once.

## Scope

- Support macOS and Windows only.
- Use uv and the MoneyPrinterTurbo CLI only.
- Do not start Docker, WebUI, or API services.
- Do not run multiple video jobs concurrently.
- Pass additional video requirements after `--`. Run `cli.py --help` once only when an unfamiliar option must be verified.
