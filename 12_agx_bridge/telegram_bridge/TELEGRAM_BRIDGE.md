# AGX Bridge — Telegram Bridge

Forwards notifications to Telegram via the AGX machine's curl.

## Usage

```bash
ssh shino@10.0.4.69 "curl -s -X POST https://api.telegram.org/bot<TOKEN>/sendMessage \
  -d chat_id=<CHAT_ID> -d text='message'"
```

## Status

Telegram bridge not required — Telegram notifications already work from the Windows host via tg_notify.py.
