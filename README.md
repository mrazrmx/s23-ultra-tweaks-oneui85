# S23 Ultra Tweaks — One UI 8.5 Port

> **Port comunitário do [`dtechterminal/s23-ultra-tweaks`](https://github.com/dtechterminal/s23-ultra-tweaks) adaptado para Galaxy S23 Ultra rodando One UI 8.5 (Android 16 / kernel `5.15.189`).**

[![Latest Release](https://img.shields.io/github/v/release/mrazrmx/s23-ultra-tweaks-oneui85?label=One%20UI%208.5%20Port)](https://github.com/mrazrmx/s23-ultra-tweaks-oneui85/releases/latest)
[![Firmware](https://img.shields.io/badge/Firmware-S918BXXSAFZH3%20(ZTO)-blue)](https://github.com/mrazrmx/s23-ultra-tweaks-oneui85/releases/tag/payloads-S918BXXSAFZH3)
[![Kernel](https://img.shields.io/badge/Kernel-5.15.189--android13--8-green)](#o-que-foi-adaptado-para-a-one-ui-85)

---

## Por que existe este port?

O projeto original [**s23-ultra-tweaks**](https://github.com/dtechterminal/s23-ultra-tweaks) (criado por **dtechterminal**) tem como alvo a **One UI 9.0 (Android 17 / kernel `5.15.197`)**.

Porém, a One UI 9.0 é a última atualização do Galaxy S23 Ultra, removeu bibliotecas importantes de sistema/câmera e trouxe regressões que a Samsung planeja corrigir apenas na One UI 9.5 (que o S23 não receberá). Este repositório mantém um **port dedicado e independente para quem prefere permanecer na One UI 8.5**, trazendo os mesmos recursos do projeto original — sem risco de atualização cruzada com a One UI 9.0.

- **Numeração sincronizada:** a versão deste port (`v1.8.24`) acompanha a numeração do projeto original para facilitar saber exatamente quais correções do upstream já foram portadas.
- **Canal de atualização isolado:** `updateJson` e `PAYLOAD_URL` apontam exclusivamente para este repositório (`mrazrmx/s23-ultra-tweaks-oneui85`).
- **Sem escrita em partições:** todas as alterações funcionam via overlay, bind mount, carregamento de módulos ou flags em runtime — um reboot sempre devolve o aparelho ao estado stock.

---

## Novidades deste port

- **v1.8.24** — Sincronizado com `v1.8.23` e `v1.8.24` do upstream (suporte a novas firmwares da One UI 9.0 no upstream). Mantém todas as adaptações da One UI 8.5 (`hideksu-ed158a94-4` ocultando `df.root` + `me.weishu.kernelsu`, WebUI compacta, `audioeraser` corrigido e `payloads-S918BXXSAFZH3` 100% compatível).
- **v1.8.22** — Sincronizado com `v1.8.21` e `v1.8.22` do upstream: `nowbriefnews` agora detecta quando o Now Brief 7.4+ não suporta o card de Notícias e informa no status/log, e o relatório de bugs passa a registrar a origem do nome do Quick Share. Mantém todas as adaptações da One UI 8.5 (`payloads-S918BXXSAFZH3` 100% compatível).
- **v1.8.20** — Sincronizado com a `v1.8.20` do upstream: 3 novos tweaks (**`lmkfix`** para reduzir recarregamentos de apps em segundo plano, **`netspeed`** para exibir velocidade de rede nativa na barra de status e **`nosecure`** para prints/gravação de tela em apps bloqueados), gravador de log ~9x mais leve, fix de overlays empilhados em `/system/etc` + desanexação limpa de `sysbase`, e fix ao desfazer `usbncm`. Mantém a barra compacta da WebUI e o fix do `audioeraser` (`libmediacontextanalyzer.so` + `libvideo-highlight-arm64-v8a.so`) da One UI 8.5.
- **v1.8.19** — Sincronizado com a `v1.8.19` do upstream: nova WebUI em **Material 3 Expressive** (cores dinâmicas do wallpaper, busca, chips de categoria e tela cheia durante o apply), apply muito mais rápido (~25 s com framework restart no final e reuso do `odex`/`vdex` do `hideksu` entre reboots), e 3 novos tweaks: **`camlab`** (Camera Lab: Super Steady & Night Hyperlapse + adaptador DOF), **`usbncm`** (tethering USB CDC-NCM para Mac com nome real do aparelho) e **`applehotspot`** (hotspot anunciado como Personal Hotspot de iPhone). Todos os payloads da One UI 8.5 (`payloads-S918BXXSAFZH3`) permanecem 100% compatíveis.
- **v1.8.18** — Primeiro lançamento completo para One UI 8.5 (`SM-S918B`, `S918BXXSAFZH3`, kernel `5.15.189`), já sincronizado com todas as melhorias da `v1.8.18` do upstream: `hideksu` com dex alinhado (`zipalign`) + `odex`/`vdex` compilado no aparelho + visibilidade para o package installer, módulos de kernel Wi-Fi/AirDrop (`kiwi_v2.ko`, `wonder.ko`, `mhifix.ko`, `bwfix.ko`) compilados para `5.15.189` com 0 símbolos indefinidos, payloads nativos do S24 Android 16 (`S928BXXS6DZH2`), `chargewatts` adaptado ao `ChargingNotification` da 8.5, `cam24patch` para `CameraResolutionMap` e `nhpatch` corrigido.

---

## Compatibilidade testada

| Item | Versão validada |
|---|---|
| **Modelo** | Galaxy S23 Ultra (`SM-S918B`, CSC `ZTO`) |
| **Sistema** | One UI 8.5 / Android 16 |
| **Firmware** | `S918BXXSAFZH3` |
| **Kernel** | `5.15.189-android13-8-33413713-abS918BXXSAFZH3` |
| **Root** | [DFRoot 4.7](https://github.com/diabl0w/DFRoot) + [KernelSU `samsung-v2.2`](https://github.com/diabl0w/KernelSU/releases/tag/samsung-v2.2) |

> **Atenção:** o DFRoot exige especificamente o **KernelSU Samsung build (`samsung-v2.2`)** do `diabl0w`. Instalar a build genérica oficial do KernelSU junto com o DFRoot causa bootloop.

---

## O que foi adaptado para a One UI 8.5

1. **Módulos de kernel para `5.15.189` (AirDrop & Wi-Fi 7):**
   - Árvore de kernel reconstruída com `UTS_RELEASE="5.15.189-android13-8-33413713-abS918BXXSAFZH3"` e `Module.symvers.base` gerado a partir dos 367 `.ko` stock de `vendor_dlkm.img` (0 CRC mismatches no `kocompat.py`).
   - `kiwi_v2.ko`: compatibilidade com `cnss2.h` da 5.15.189 (`CNSS_SYS_REBOOT=7`) e `CONFIG_WLAN_TX_MON_2_0=y` (0 símbolos indefinidos).
   - `wonder.ko`: adaptado ao `mac80211` do kernel 5.15 (`is_valid_ack_signal`, `HAS_RATE_CONTROL`, `wonder_set_rts_threshold`, `kstrtobool`).
   - `mhifix.ko` e `bwfix.ko`: todos os 12 offsets de `struct mhi_device` / `struct mhi_controller` validados com `_Static_assert` contra os headers `5.15.189`.
2. **Patches de APK/JAR para Android 16 / One UI 8.5:**
   - **HideKSU (`services.jar`):** ajuste em `tools/hideksupatch.sh` para lidar com diretivas `.line` no smali da 8.5 + dex alinhado (`zipalign`) e compilação `odex`/`vdex` no aparelho. Validado em apps bancários (BTG, Nubank, C6, Inter, Binance).
   - **ChargeWatts & Wi-Fi 7 Icon (`SystemUI.apk` + `AODService.apk`):** `noticehook.py` adaptado para `ChargingNotification.getContentText()` (substituindo o lambda `ChargingNotification$show$1` da 9.0).
   - **24 fps + 10x no Vídeo Pro (`SamsungCamera.apk`):** `cam24patch.py` adaptado para as classes não ofuscadas `CameraResolutionMap.initializeBackVideoResolutionMapMap()` e `ProVideoZoomController.isSecondTeleLensSupported()`.
   - **Adaptive Color Tone & Notification Highlights (`SecSettings.apk`):** `eadpatch.py` validado + correção de off-by-one no `nhpatch.py` para `SecNotificationIntelligenceController.getAvailabilityStatus()`.
3. **Payloads nativos Android 16 (`S928BXXS6DZH2`):**
   - `colortone`, `audioeraser`, `galaxyai` e `settingssearch` empacotados a partir da firmware Android 16 / One UI 8.5 do Galaxy S24 Ultra (`S928BXXS6DZH2`), evitando incompatibilidade de `minSdkVersion` com APKs da One UI 9.0.

---

## Instalação

1. Instale o [**DFRoot 4.7**](https://github.com/diabl0w/DFRoot/releases/latest) e o [**KernelSU `samsung-v2.2`**](https://github.com/diabl0w/KernelSU/releases/tag/samsung-v2.2).
2. Abra o **DFRoot** e toque em **LAUNCH ROOT**.
3. Baixe o `s23-ultra-tweaks-v1.8.24.zip` na [última release](https://github.com/mrazrmx/s23-ultra-tweaks-oneui85/releases/latest).
4. No **KernelSU → Modules → Install**, selecione o ZIP e reinicie.
5. Após reiniciar, ative o root no DFRoot, abra **KernelSU → Modules → S23 Ultra Tweaks (One UI 8.5)** (ícone de página), escolha os tweaks desejados e toque em **Apply**.
   - Os payloads necessários são baixados automaticamente da release [`payloads-S918BXXSAFZH3`](https://github.com/mrazrmx/s23-ultra-tweaks-oneui85/releases/tag/payloads-S918BXXSAFZH3) com verificação SHA-256.
   - Recomenda-se ativar **HideKSU** primeiro para validar seus apps bancários antes de habilitar os demais recursos.

---

## Recursos disponíveis

Mesma organização em 6 categorias da WebUI e do `install.sh`:

- **Conectividade:** AirDrop com iPhone/Mac (`airdrop`), Wi-Fi 7 MLO (`wifi7`), ícone Wi-Fi 7 (`wifi7icon`), Hotspot 6 GHz (`hotspot6g`).
- **Câmera:** Log Video + LUTs (`logvideo`), Motor HDR 2023 (`hdr2023`), Camera HDR extra (`camerahdr`), Selfie 10-bit (`tenbit`), 4K60 em todas as lentes (`uhd60lenses`), 24 fps + 10x em 25/48/50 fps no Vídeo Pro (`profps`), Trava horizontal 30° & Visão do Diretor (`camextras`), Enquadramento automático (`autoframe`), Anamórfico (`anamorphic`), Armazenamento externo (`extstorage`), Controles Pro extras (`prowbtint`, `zoomrocker`, `videosoftening`, `afcontrol`, `aelimit`, `slowmoaf`, `wideflash`).
- **Tela & Carregamento:** Watts de carregamento na tela de bloqueio, AOD e notificação (`chargewatts`), Wallpaper no AOD (`display`), Tom de cor adaptável (`colortone`), Clima ao vivo na tela de bloqueio (`weather`), Renderização Skia Vulkan (`vulkan`).
- **Galaxy AI & Apps:** Audio Eraser (`audioeraser`), Now Brief / Creative Studio / Call Assist (`galaxyai`), Notícias no Now Brief (`nowbriefnews`), Nova busca de Ajustes (`settingssearch`), Destaques de notificação (`highlights`), Ditado Rambler no Gboard (`rambler`), Call Screen (`callscreen`), Barge-in (`bargein`).
- **Sistema & Bateria:** Saúde da bateria e ciclos (`battery`), HideKSU — ocultar KernelSU e mounts de apps bancários (`hideksu`), Fix de bateria do Galaxy Watch (`wearretry`), VoIP mais alto (`features`).
- **Operadora:** Gravação de chamadas (`callrec`), Dual 5G (`dual5g`), Somente 5G NR (`nronly`). *(Tweaks exclusivos da Índia `india` e `natroam` ficam desabilitados automaticamente em aparelhos `ZTO`/One UI 8.5.)*

---

## Créditos

- **Projeto original (One UI 9.0):** [`dtechterminal/s23-ultra-tweaks`](https://github.com/dtechterminal/s23-ultra-tweaks) — todo o mérito da arquitetura, scripts, engenharia reversa e WebUI pertence ao autor original.
- **Root em bootloader bloqueado:** [`diabl0w/DFRoot`](https://github.com/diabl0w/DFRoot) e [`diabl0w/KernelSU`](https://github.com/diabl0w/KernelSU).
- **Port e manutenção One UI 8.5 (`S918BXXSAFZH3`):** [`mrazrmx`](https://github.com/mrazrmx).
