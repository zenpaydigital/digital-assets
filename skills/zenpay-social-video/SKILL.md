---
name: zenpay-social-video
description: Padrões para vídeos da ZenPay em redes sociais (reels, shorts, TikTok, vídeos institucionais), incluindo roteiro, legendas, trilha e locução com as vozes oficiais. Use ao criar ou roteirizar vídeos da ZenPay.
---

# ZenPay — Vídeos

Siga primeiro `zenpay-brand`, `brand/tokens.json` e, para voz, serviços e Bolepix, `skills/zenpay-social/references/conteudo.md`. Reaproveite o visual dos templates de `zenpay-social` (degradê, cards, tipografia).

## Especificações
- Vertical 1080×1920 (reels/shorts/stories) · Horizontal 1920×1080 · 30 fps · MP4 H.264, áudio AAC.
- Duração: reels/shorts 15–45s; institucional ≤ 90s.

## Estrutura
1. **Gancho** (0–3s): promessa ou pergunta, texto grande na tela.
2. **Desenvolvimento**: 1 ideia, cortes a cada 2–4s.
3. **CTA + logo** (últimos 3s), logo versão adequada ao fundo.

## Legendas
Sempre legendar (pt-BR), fonte do heading, alto contraste, dentro da área segura.

## Voz e áudio
- Locução: use as vozes de `assets/voices/voices.json` (ElevenLabs, via `voice_id`). Nunca escolha voz fora da lista sem aprovação.
- Trilha de `assets/audio/`; volume da trilha ≈ -20 dB sob a locução.

## Entrega
Roteiro (cena, texto na tela, locução, duração) + arquivo final `zenpay_<tema>_<formato>_<AAAAMMDD>.mp4` + legenda do post.
