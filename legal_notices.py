"""Render Vocogni's version-controlled legal and safety notices."""
from __future__ import annotations

from pathlib import Path
from typing import Any

from i18n import current_language


_ROOT = Path(__file__).resolve().parent
NOTICE_FILES = {
    "terms": ("Terms of Use (prototype draft)", _ROOT / "docs" / "legal" / "terms-of-service.md"),
    "privacy": ("Privacy Policy (prototype draft)", _ROOT / "PRIVACY_POLICY.md"),
    "ai_safety": ("AI Use and Safety Notes", _ROOT / "docs" / "legal" / "ai-use-and-safety.md"),
}

DRAFT_NOTICE = (
    "Prototype draft only. These notices are not final public legal terms: "
    "the operator identity, monitored contact details, data-retention and deletion "
    "processes, and legal review must be completed before public launch."
)

DRAFT_NOTICE_ID = (
    "Draf prototipe saja. Pemberitahuan ini bukan ketentuan hukum publik final: "
    "identitas operator, detail kontak yang dipantau, proses retensi dan penghapusan data, "
    "serta peninjauan hukum harus diselesaikan sebelum peluncuran publik."
)

NOTICE_SUMMARIES_ID = {
    "terms": (
        "**Ringkasan singkat**\n\n"
        "- Vocogni adalah prototipe pembelajaran, bukan asesmen sekolah resmi.\n"
        "- Periksa jawaban penting dengan guru atau materi pelajaran Anda.\n"
        "- Ketentuan dan detail kontak masih dalam proses penyelesaian.\n"
        "- Jangan menganggap draf ini sebagai izin final atau bukti kepatuhan hukum."
    ),
    "privacy": (
        "**Ringkasan singkat**\n\n"
        "- Vocogni menyimpan kemajuan belajar dan informasi yang Anda pilih untuk dimasukkan.\n"
        "- Bimbingan AI opsional mengirimkan pesan Anda saat ini hanya setelah operator mengaktifkan fitur dan Anda menyetujuinya untuk sesi tersebut. Riwayat percakapan AI sebelumnya dan ringkasan pembelajaran tersimpan merupakan pilihan berbagi terpisah; keduanya nonaktif secara bawaan.\n"
        "- Nama, email, catatan tersimpan, target, dan ID akun Anda tidak ditambahkan ke ringkasan konteks AI.\n"
        "- Retensi penyedia, penggunaan data untuk pelatihan, dan lokasi data bergantung pada penyedia dan harus ditinjau.\n"
        "- Penggunaan oleh anak belum disetujui sampai peninjauan dan perlindungan yang diwajibkan selesai."
    ),
    "ai_safety": (
        "**Ringkasan singkat**\n\n"
        "- Perintah Panduan Belajar lokal berfungsi tanpa AI generatif.\n"
        "- Bimbingan AI terbuka bersifat opsional, nonaktif secara bawaan, dan memerlukan persetujuan khusus sesi.\n"
        "- Pesan Anda saat ini dikirim hanya setelah operator mengaktifkan bimbingan AI eksternal dan Anda menyetujuinya untuk sesi tersebut. Hingga delapan pesan bimbingan AI sebelumnya dan ringkasan belajar tersimpan hanya disertakan jika pilihan berbagi terpisahnya diaktifkan.\n"
        "- AI dapat melakukan kesalahan. Periksa jawaban penting dengan materi pelajaran tepercaya atau guru.\n"
        "- Jangan masukkan kata sandi, detail kontak, lokasi presisi, atau informasi sensitif.\n"
        "- Aplikasi tidak dipantau secara langsung; kontak keselamatan yang dipantau dan peninjauan keselamatan anak masih belum tersedia."
    ),
}

NOTICE_SUMMARIES = {
    "terms": (
        "**Quick read**\n\n"
        "- Vocogni is a learning prototype, not an official school assessment.\n"
        "- Check important answers with your teacher or course materials.\n"
        "- The rules and contact details are still being completed.\n"
        "- Do not treat this draft as final permission or proof of legal compliance."
    ),
    "privacy": (
        "**Quick read**\n\n"
        "- Vocogni saves learning progress and details you choose to enter.\n"
        "- Optional AI tutoring sends your current prompt only after the operator enables the feature and you opt in for the session. Prior AI chat history and saved learning summaries are separate optional sharing choices, both off by default.\n"
        "- Your name, email, saved notes, milestones, and account ID are not added to the AI context summary.\n"
        "- Provider retention, training, and data location depend on the provider and must be reviewed.\n"
        "- Child-facing use is not cleared until required reviews and safeguards are completed."
    ),
    "ai_safety": (
        "**Quick read**\n\n"
        "- Local Study Guide commands work without generative AI.\n"
        "- Open-ended AI tutoring is optional, off by default, and requires session opt-in.\n"
        "- Your current message is sent only after the operator enables external AI tutoring and you opt in for the session. Up to 8 prior AI-tutoring messages and a saved learning summary are included only when their separate sharing choices are enabled.\n"
        "- AI can make mistakes. Check important answers with trusted course materials or a teacher.\n"
        "- Do not enter passwords, contact details, precise location, or sensitive information.\n"
        "- The app is not watched live; a monitored safety contact and child-safety review are still outstanding."
    ),
}


def load_notice(name: str) -> str:
    """Load one approved notice by stable key; reject unknown keys."""
    if name not in NOTICE_FILES:
        raise KeyError(f"Unknown legal notice: {name}")
    _title, path = NOTICE_FILES[name]
    if current_language() == "id":
        translated_paths = {
            "terms": _ROOT / "docs" / "legal" / "id" / "terms-of-service.md",
            "privacy": _ROOT / "docs" / "legal" / "id" / "PRIVACY_POLICY.md",
            "ai_safety": _ROOT / "docs" / "legal" / "id" / "ai-use-and-safety.md",
        }
        translated_path = translated_paths.get(name)
        if translated_path is not None and translated_path.is_file():
            path = translated_path
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise RuntimeError(f"Legal notice file is unavailable: {path.name}") from exc


def render_legal_notices(st: Any, compact: bool = False) -> None:
    """Render collapsed notices for easy access from login and Settings."""
    is_indonesian = current_language() == "id"
    draft_notice = DRAFT_NOTICE_ID if is_indonesian else DRAFT_NOTICE
    if compact:
        st.caption(draft_notice)
    else:
        st.info(draft_notice)

    summaries = NOTICE_SUMMARIES_ID if is_indonesian else NOTICE_SUMMARIES
    for name in ("terms", "privacy", "ai_safety"):
        title, _path = NOTICE_FILES[name]
        with st.expander(title, expanded=False):
            st.markdown(summaries[name])
            st.markdown("---")
            st.markdown(load_notice(name))
