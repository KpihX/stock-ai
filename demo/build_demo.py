"""Build high-quality Stock AI demo video (inspired by stockline-jarvis-demo.mp4).

Features:
- Crisp title & closing slides (Pillow -> 1920x1080)
- Top chapter banner bar on every screen-recording clip
- Pixel-accurate boxblur on sensitive WhatsApp contacts, autofill popups, and prior personal chats
- Original live call audio preserved (1.0x, no voiceover talking over the real conversation)
- High-quality French edge-tts voiceover on narrated chapters
"""

import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_DEMO = Path("/home/kpihx/Labs/Pro/Stockline/stock-ai/demo")
BUILD_DIR = Path("/var/tmp/stock_ai_demo_prep/v2_build")
BUILD_DIR.mkdir(parents=True, exist_ok=True)
REPO_DEMO.mkdir(parents=True, exist_ok=True)

V1 = "/home/kpihx/Videos/BigShot/BigShot from 2026-12-03 21-45-52.mp4"
V2 = "/home/kpihx/Videos/BigShot/BigShot from 2026-12-03 22-49-18.mp4"
FINAL = str(REPO_DEMO / "stock-ai-demo.mp4")

VOICE = "fr-FR-HenriNeural"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def get_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def make_tts(text: str, out_mp3: Path, rate: str = "+6%") -> float:
    run(
        [
            "edge-tts",
            "--voice",
            VOICE,
            f"--rate={rate}",
            "--text",
            text,
            "--write-media",
            str(out_mp3),
        ]
    )
    return get_duration(out_mp3)


def make_title_slide(out_png: Path) -> None:
    img = Image.new("RGB", (1920, 1080), "#FAF9F5")
    d = ImageDraw.Draw(img)
    f_tag = ImageFont.truetype(FONT_BOLD, 24)
    f_h1 = ImageFont.truetype(FONT_BOLD, 68)
    f_sub = ImageFont.truetype(FONT_REG, 32)
    f_kpi_v = ImageFont.truetype(FONT_BOLD, 42)
    f_kpi_l = ImageFont.truetype(FONT_REG, 22)
    f_foot = ImageFont.truetype(FONT_REG, 22)

    # Top accent bar
    d.rectangle([0, 0, 1920, 10], fill="#15803D")

    d.text((120, 140), "STOCK AI  ·  AGENTIC WHATSAPP ORDER INTAKE", fill="#15803D", font=f_tag)
    d.text((120, 210), "Prise de commande omnicanale", fill="#111827", font=f_h1)
    d.text((120, 295), "par WhatsApp & VoIP temps réel", fill="#15803D", font=f_h1)
    d.text(
        (120, 410),
        "Appels VoIP WebRTC · Notes vocales · Photos manuscrites · Validation Human-in-the-Loop",
        fill="#4B5563",
        font=f_sub,
    )

    cards = [
        ("VoIP 48 kHz", "Appel WhatsApp réel\nWebRTC Opus + VAD"),
        ("Whisper v3", "Transcription temps réel\n& notes vocales .ogg"),
        ("Nemotron VL", "OCR bons manuscrits\n+ matching catalogue"),
        ("0 € SaaS", "100 % local-first +\nNVIDIA NIM léger"),
    ]
    x0, y0, cw, ch, gap = 120, 560, 395, 220, 33
    for i, (val, lbl) in enumerate(cards):
        cx = x0 + i * (cw + gap)
        d.rounded_rectangle([cx, y0, cx + cw, y0 + ch], radius=18, fill="#FFFFFF", outline="#E5E7EB", width=2)
        d.rectangle([cx + 28, y0 + 28, cx + 90, y0 + 34], fill="#15803D")
        d.text((cx + 28, y0 + 56), val, fill="#111827", font=f_kpi_v)
        d.multiline_text((cx + 28, y0 + 125), lbl, fill="#4B5563", font=f_kpi_l, spacing=6)

    d.line([(120, 960), (1800, 960)], fill="#E5E7EB", width=2)
    d.text((120, 985), "stock-ai.kpihx-labs.com  ·  github.com/KpihX/stock-ai", fill="#6B7280", font=f_foot)
    img.save(out_png)


def make_closing_slide(out_png: Path) -> None:
    img = Image.new("RGB", (1920, 1080), "#FAF9F5")
    d = ImageDraw.Draw(img)
    f_tag = ImageFont.truetype(FONT_BOLD, 24)
    f_h1 = ImageFont.truetype(FONT_BOLD, 58)
    f_sub = ImageFont.truetype(FONT_REG, 28)
    f_ch = ImageFont.truetype(FONT_BOLD, 30)
    f_cb = ImageFont.truetype(FONT_REG, 23)
    f_foot = ImageFont.truetype(FONT_BOLD, 26)

    d.rectangle([0, 0, 1920, 10], fill="#15803D")
    d.text((120, 110), "ARCHITECTURE & PHILOSOPHIE", fill="#15803D", font=f_tag)
    d.text((120, 165), "Zéro abonnement SaaS, 100 % déployé", fill="#111827", font=f_h1)
    d.text(
        (120, 245),
        "De la capture WhatsApp jusqu'à la mise à jour PostgreSQL et confirmation client",
        fill="#4B5563",
        font=f_sub,
    )

    cols = [
        (
            "Omnicanal natif",
            "• Appels WhatsApp VoIP (Baileys + werift)\n"
            "• Notes vocales .ogg (Whisper Large v3)\n"
            "• Photos manuscrites (Nemotron 3.5 VL)\n"
            "• Allowlist stricte sur clients enregistrés",
        ),
        (
            "0 € abonnement API",
            "• Bridge WhatsApp & WebRTC 100 % local\n"
            "• Fallbacks locaux (Tesseract, Whisper)\n"
            "• Inférence NVIDIA NIM légère & hot-reload\n"
            "• Config unique config.jsonc sans redémarrage",
        ),
        (
            "Prêt à tester en direct",
            "• Dashboard Vercel + API Docker Homelab\n"
            "• Pipeline temps réel (SSE) & logs complets\n"
            "• Validation HITL (Approve / Reject + stock)\n"
            "• Code ouvert : github.com/KpihX/stock-ai",
        ),
    ]
    x0, y0, cw, ch, gap = 120, 340, 530, 440, 45
    for i, (title, body) in enumerate(cols):
        cx = x0 + i * (cw + gap)
        d.rounded_rectangle([cx, y0, cx + cw, y0 + ch], radius=20, fill="#FFFFFF", outline="#E5E7EB", width=2)
        d.rounded_rectangle([cx + 28, y0 + 28, cx + cw - 28, y0 + 88], radius=10, fill="#ECFDF5")
        d.text((cx + 46, y0 + 42), title, fill="#15803D", font=f_ch)
        d.multiline_text((cx + 32, y0 + 120), body, fill="#374151", font=f_cb, spacing=18)

    d.rounded_rectangle([120, 860, 1800, 960], radius=16, fill="#111827")
    d.text(
        (160, 895),
        "Démo live : https://stock-ai.kpihx-labs.com    ·    Code : https://github.com/KpihX/stock-ai",
        fill="#FFFFFF",
        font=f_foot,
    )
    img.save(out_png)


def render_slide_clip(png: Path, text: str, out_mp4: Path, pad_tail: float = 0.6) -> None:
    tts_mp3 = out_mp4.with_suffix(".mp3")
    dur = make_tts(text, tts_mp3) + pad_tail
    run(
        [
            "ffmpeg",
            "-y",
            "-loop",
            "1",
            "-i",
            str(png),
            "-i",
            str(tts_mp3),
            "-t",
            f"{dur:.2f}",
            "-vf",
            "fps=30,format=yuv420p",
            "-af",
            f"apad=whole_dur={dur:.2f}",
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "19",
            "-c:a",
            "aac",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-b:a",
            "192k",
            str(out_mp4),
        ]
    )


def build_blur_filter(base_label: str, blurs: list[tuple[int, int, int, int, float, float]]) -> tuple[str, str]:
    """Apply pixel-accurate timed boxblurs on 2560x1510 cropped frame (after top-90px crop).

    Each blur tuple is (x, y, w, h, t_start, t_end) in source-relative time (before setpts).
    """
    if not blurs:
        return "", base_label
    parts = []
    cur = base_label
    for idx, (x, y, w, h, t0, t1) in enumerate(blurs):
        b_in = f"bsrc{idx}"
        m_in = f"main{idx}"
        b_out = f"blur{idx}"
        nxt = f"ov{idx}"
        parts.append(f"[{cur}]split=2[{m_in}][{b_in}]")
        parts.append(f"[{b_in}]crop={w}:{h}:{x}:{y},boxblur=24:2[{b_out}]")
        enable = f":enable='between(t,{t0:.2f},{t1:.2f})'" if t1 > 0 else ""
        parts.append(f"[{m_in}][{b_out}]overlay={x}:{y}{enable}[{nxt}]")
        cur = nxt
    return ";".join(parts), cur


def render_screen_clip(
    clip_id: str,
    src: str,
    start: float,
    end: float,
    banner: str,
    blurs: list[tuple[int, int, int, int, float, float]],
    tts_text: str | None = None,
    keep_original_audio: bool = False,
    max_speed: float = 2.2,
) -> Path:
    out_mp4 = BUILD_DIR / f"{clip_id}.mp4"
    src_dur = end - start

    if keep_original_audio:
        speed = 1.0
        target_dur = src_dur
        audio_input = None
    else:
        assert tts_text is not None
        tts_mp3 = BUILD_DIR / f"{clip_id}.mp3"
        tts_dur = make_tts(tts_text, tts_mp3)
        target_dur = tts_dur + 0.4
        speed = max(1.0, min(max_speed, src_dur / target_dur))
        audio_input = tts_mp3

    pts_factor = 1.0 / speed
    # Crop out top OS + browser bookmarks bar (90px) -> 2560x1510
    fc_parts = ["[0:v]crop=2560:1510:0:90[c0]"]
    blur_fc, cur = build_blur_filter("c0", blurs)
    if blur_fc:
        fc_parts.append(blur_fc)

    # Escape banner text for ffmpeg drawtext
    safe_banner = banner.replace(":", "\\:").replace("'", "\\'")
    # Scale to 1920x1036 and pad 44px dark header bar at top -> 1920x1080
    tail = (
        f"[{cur}]setpts={pts_factor:.5f}*PTS,"
        f"scale=1920:1036:force_original_aspect_ratio=decrease,"
        f"pad=1920:1080:(ow-iw)/2:44+(1036-ih)/2:#0F172A,"
        f"drawbox=x=0:y=0:w=1920:h=44:color=#0F172A@1:t=fill,"
        f"drawbox=x=0:y=42:w=1920:h=2:color=#15803D@1:t=fill,"
        f"drawtext=fontfile={FONT_BOLD}:text='{safe_banner}':x=28:y=12:fontsize=20:fontcolor=#F8FAFC,"
        f"fps=30,format=yuv420p[vout]"
    )
    fc_parts.append(tail)
    fc = ";".join(fc_parts)

    cmd = ["ffmpeg", "-y", "-ss", f"{start:.2f}", "-to", f"{end:.2f}", "-i", src]
    if audio_input:
        cmd += ["-i", str(audio_input)]
        cmd += [
            "-filter_complex",
            fc + f";[1:a]apad=whole_dur={target_dur:.2f}[aout]",
            "-map",
            "[vout]",
            "-map",
            "[aout]",
            "-t",
            f"{target_dur:.2f}",
        ]
    else:
        # Preserve original live call audio, lightly cleaned (highpass + loudnorm)
        cmd += [
            "-filter_complex",
            fc + ";[0:a]highpass=f=80,loudnorm=I=-16:TP=-1.5:LRA=11[aout]",
            "-map",
            "[vout]",
            "-map",
            "[aout]",
        ]

    cmd += [
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "19",
        "-c:a",
        "aac",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-b:a",
        "192k",
        str(out_mp4),
    ]
    run(cmd)
    print(f"Built {clip_id}: dur={get_duration(out_mp4):.2f}s (speed={speed:.2f}x, live_audio={keep_original_audio})")
    return out_mp4


def main() -> None:
    segs: list[Path] = []

    # 00. Title slide
    title_png = BUILD_DIR / "00_title.png"
    make_title_slide(title_png)
    s00 = BUILD_DIR / "00_title.mp4"
    render_slide_clip(
        title_png,
        "Voici Stock AI, une plateforme de prise de commande omnicanale par WhatsApp, "
        "capable de traiter en temps réel des appels VoIP, des notes vocales et des photos de bons manuscrits.",
        s00,
    )
    segs.append(s00)

    # 01. Login page + QR scan & WhatsApp pairing (v1 00:00 -> 00:34)
    # Blur personal WhatsApp contacts list on right (x=1715, y=60, w=845, h=1450) from t=0 to t=12.5
    # Blur autofill password dropdown on login form (x=540, y=580, w=560, h=520) from t=1.5 to t=3.2
    segs.append(
        render_screen_clip(
            "01_login_pairing",
            V1,
            start=0.0,
            end=34.0,
            banner="01 · CONNEXION & APPAIRAGE WHATSAPP | Authentification admin · Scan QR · Session persistante",
            blurs=[
                (1715, 60, 845, 1450, 0.0, 12.6),
                (540, 580, 560, 520, 1.4, 3.3),
            ],
            tts_text=(
                "L'administrateur se connecte d'abord avec ses identifiants, puis génère un QR code dans les paramètres. "
                "Un simple scan depuis WhatsApp connecte instantanément la ligne au bridge local."
            ),
            max_speed=2.4,
        )
    )

    # 02. Clients allowlist & Products catalogue (v1 03:18 -> 03:38)
    # Blur right WhatsApp chat completely during this catalogue/allowlist showcase so viewer focuses on UI
    segs.append(
        render_screen_clip(
            "02_clients_products",
            V1,
            start=198.0,
            end=218.0,
            banner="02 · ALLOWLIST CLIENTS & CATALOGUE PRODUITS | Seuls les clients enregistrés sont traités",
            blurs=[
                (1715, 60, 845, 1450, 0.0, 20.0),
            ],
            tts_text=(
                "Par sécurité métier, la plateforme applique une liste blanche stricte : seuls les clients enregistrés sont pris en charge. "
                "Les commandes sont ensuite normalisées automatiquement sur le catalogue produits et les stocks en base."
            ),
            max_speed=1.8,
        )
    )

    # 03a. Intro to Real WhatsApp VoIP Call (v2 01:13 -> 01:19, brief TTS intro right as call rings)
    segs.append(
        render_screen_clip(
            "03a_voip_intro",
            V2,
            start=73.0,
            end=79.5,
            banner="03 · APPEL WHATSAPP VOIP EN DIRECT | Sonnerie entrante · Décrochage WebRTC Opus 48 kHz",
            blurs=[
                (1715, 60, 845, 1450, 0.0, 7.0),
            ],
            tts_text="Premier cas d'usage : un véritable appel WhatsApp VoIP en direct. Écoutons l'échange réel.",
            max_speed=1.2,
        )
    )

    # 03b. LIVE CALL WITH ORIGINAL AUDIO (v2 01:19.5 -> 02:39.0) — NO VOICEOVER!
    # Shows live conversation, Products & Pipeline glance, and scrolling full dialogue transcript!
    # Blur ALL prior personal WhatsApp chat messages on right pane (x=1715, y=60, w=845, h=1320)
    segs.append(
        render_screen_clip(
            "03b_voip_live_audio",
            V2,
            start=79.5,
            end=159.0,
            banner="03 · APPEL WHATSAPP VOIP EN DIRECT (AUDIO RÉEL) | WebRTC Opus · Transcription temps réel",
            blurs=[
                (1715, 60, 845, 1360, 0.0, 80.0),
            ],
            keep_original_audio=True,
        )
    )

    # 03c. Post-call HITL approval + WhatsApp confirmation (v2 02:39 -> 02:55)
    # Blur top personal messages (y=60..860) while keeping Stock AI confirmation bubbles at bottom SHARP!
    segs.append(
        render_screen_clip(
            "03c_voip_approve",
            V2,
            start=159.0,
            end=175.0,
            banner="03 · VALIDATION HITL POST-APPEL | Création auto de la commande · Validation 1-clic · Confirmation WhatsApp",
            blurs=[
                (1715, 60, 845, 820, 0.0, 17.0),
            ],
            tts_text=(
                "Dès la fin de l'appel, l'agent extrait les produits et quantités dans le tableau de bord. "
                "Le gérant approuve en un clic, le stock se met à jour et le client reçoit sa confirmation sur WhatsApp."
            ),
            max_speed=1.6,
        )
    )

    # 04. Case 2: Voice Note (.ogg) + Pipeline view + HITL approval (v1 04:20 -> 05:02)
    # Blur older messages at top of right phone (y=60..920)
    segs.append(
        render_screen_clip(
            "04_voice_note",
            V1,
            start=260.0,
            end=302.0,
            banner="04 · NOTE VOCALE WHATSAPP (.OGG) | Whisper v3 · Graphe Pipeline temps réel · Validation HITL",
            blurs=[
                (1715, 60, 845, 920, 0.0, 43.0),
            ],
            tts_text=(
                "Deuxième cas : une note vocale WhatsApp. On suit en direct l'exécution sur le graphe du pipeline : "
                "transcription Whisper, structuration sur le catalogue, puis approbation humaine avec commentaire renvoyé au client."
            ),
            max_speed=2.4,
        )
    )

    # 05a. Case 3: Handwritten Image OCR + Pipeline view (v1 01:07 -> 01:36)
    segs.append(
        render_screen_clip(
            "05a_image_ocr",
            V1,
            start=67.0,
            end=96.0,
            banner="05 · PHOTO BON DE COMMANDE (OCR) | Nemotron 3.5 VL 120B · Extraction manuscrite",
            blurs=[],
            tts_text=(
                "Troisième cas : une photo de bon manuscrit envoyée sur WhatsApp. "
                "Le modèle de vision Nemotron extrait chaque ligne et quantité en direct dans le pipeline."
            ),
            max_speed=3.5,
        )
    )

    # 05b. Case 3: Dashboard HITL Approval + WhatsApp Confirmation (v1 01:45 -> 02:16)
    segs.append(
        render_screen_clip(
            "05b_image_approve",
            V1,
            start=105.0,
            end=136.0,
            banner="05 · VALIDATION HITL & CONFIRMATION WHATSAPP | Approbation Dashboard · Réponse auto client",
            blurs=[],
            tts_text=(
                "La commande arrive aussitôt dans le tableau de bord. "
                "Le gérant approuve avec un commentaire, et la confirmation apparaît instantanément sur WhatsApp."
            ),
            max_speed=3.5,
        )
    )

    # 06. Closing slide
    close_png = BUILD_DIR / "06_closing.png"
    make_closing_slide(close_png)
    s06 = BUILD_DIR / "06_closing.mp4"
    render_slide_clip(
        close_png,
        "Toute cette stack fonctionne sans aucun abonnement SaaS : bridge WhatsApp local, fallbacks open source, "
        "et modèles légers NVIDIA NIM. L'application est déployée et prête à être testée en direct.",
        s06,
        pad_tail=1.0,
    )
    segs.append(s06)

    concat_txt = BUILD_DIR / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p}'" for p in segs))
    run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_txt),
            "-c:v",
            "libx264",
            "-preset",
            "fast",
            "-crf",
            "19",
            "-c:a",
            "aac",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            FINAL,
        ]
    )
    print(f"DONE: {FINAL} ({get_duration(Path(FINAL)):.2f}s)")


if __name__ == "__main__":
    main()
