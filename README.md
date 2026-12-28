# Prodarion

**From Vision to Execution.**

![Version](https://img.shields.io/badge/version-1.0.0-blue)

![Prodarion logo](assets/logo.svg)

A modular, platform-agnostic AI Product Management Framework.
Paket modular, platform-agnostic untuk mengelola discovery, business requirements, product requirements, review, dan engineering handover. Tidak membutuhkan API, framework agent, atau langganan tertentu untuk penggunaan manual. Instruksi skill berbahasa Inggris; hasil mengikuti bahasa pengguna.

## Quick start
1. Extract ZIP. Buka root repository ini dalam AI coding workspace atau unggah file yang relevan ke AI assistant.
2. Salin `projects/_template` menjadi `projects/nama-proyek`. Isi project-context dan state; catat brief dalam source-register. Jangan memasukkan kredensial atau data pasien.
3. Instruksikan AI membaca `skills/prodarion-core/SKILL.md` dan file shared yang dirujuk. Berikan project path, target pekerjaan dan sumber.
4. Review dokumen yang dihasilkan; jawab pertanyaan blocking. Setujui setiap revisi secara eksplisit sebelum melanjutkan tahap approval.
5. Untuk coding, jalankan satu session file per conversation. Pastikan prerequisite dan hasil test sesi sebelumnya terverifikasi.

## Contoh prompt
> Read skills/prodarion-core/SKILL.md and referenced standards. Work on projects/dental-clinic. Use my brief as SRC-001. Start with Business Understanding, then draft BRD. Do not invent business rules. Stop before approval; show gaps and next questions. Write outputs to project artifacts.

> Read skills/prodarion-prd/SKILL.md and required shared standards. Use the current approved BRD for projects/dental-clinic. Create PRD with atomic FR/NFR, acceptance criteria, trace registry and review handoff.

> Read skills/prodarion-build/SKILL.md. Create one self-contained coding-session file per dependency-ordered session using only the approved current PRD. Do not code; flag blockers.

## Cara penggunaan lintas platform
- Workspace AI agent yang mendukung file: buka root lengkap, gunakan skill path secara eksplisit dan pertahankan relative path.
- Chat assistant tanpa filesystem: unggah/paste SKILL.md yang dipilih, shared standards, template, dan KB proyek. Minta hasil sebagai dokumen dan simpan sendiri; perbarui KB setiap percakapan. Tidak ada dispatch otomatis tanpa kemampuan platform.
- Platform dengan native skill loader: adaptasi frontmatter dan bundling sesuai platform. Setiap skill merujuk shared resource di root; jangan mengimpor satu folder saja tanpa dependensi. Tidak ada instalasi otomatis atau klaim kompatibilitas native yang sudah diuji.
- Platform tanpa multi-agent: jalankan skill secara berurutan. Orchestrator adalah instruksi workflow, bukan runtime executable.

## Skill catalog
| Skill | Fungsi | Output utama |
|---|---|---|
| prodarion-core | Routing, state, approvals | Handover, state |
| prodarion-discover | Discovery | Business understanding |
| prodarion-brd | Business requirements | BRD |
| prodarion-prd | Product behavior | PRD, FR/NFR/AC |
| prodarion-verify | Quality gate | Review verdict |
| prodarion-build | Engineering handoff | Plan + session files |

## Folder structure
- skills/: enam SKILL.md (entry point orchestrator).
- shared/standards/: operating, traceability dan quality gates.
- shared/templates/: tujuh template output.
- workflows/: new product, new feature, change request.
- projects/_template/: knowledge base untuk proyek baru.
- examples/clinic-booking/: data sintetis, contoh dokumen dan trace registry.
- tests/: skenario evaluasi manual dan test suite mekanis.
- scripts/: validator Python 3 standard library.

## Validasi
Dari root repository:
```sh
python3 scripts/validate.py --registry examples/clinic-booking/trace-registry.json
python3 -m unittest discover -s tests -v
```
Untuk proyek sendiri, gunakan path trace-registry.json proyek tersebut. Validator tidak mengevaluasi kebenaran bisnis, keamanan sistem, atau persetujuan; review manusia dan semantic review oleh skill tetap wajib.
Contoh sintetis menggunakan persetujuan fiktif untuk mendemonstrasikan format saja; bukan otorisasi proyek asli.

## Project documentation
See [brand](BRAND.md), [roadmap](ROADMAP.md), [contributing](CONTRIBUTING.md), [security](SECURITY.md), [release notes](CHANGELOG.md), and [platform setup](docs/platform-setup.md).

## License status
No public license has been selected. See [licensing decision](LICENSE-DECISION.md) before publishing or accepting contributions.
