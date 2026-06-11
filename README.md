# 🩺 Doctor Lip-Sync AI Video Explorer

> **Internship Project — Healthcare AI Platform**  
> Compare all major open-source lip-sync models using a doctor's photo + patient script text.  
> Run on Google Colab (free T4 GPU) or AWS SageMaker.

---

## What This Does

You provide:
1. A doctor's **photo** (JPG/PNG, front-facing)
2. A **patient update script** (plain text)

Each notebook generates a **talking-head video** of the doctor speaking the script using a different open-source model. No voice recording needed — TTS is built in.

---

## Project Structure

```
doctor-lipsync-explorer/
│
├── notebooks/
│   ├── 01_sadtalker.ipynb        ← Easiest setup, natural head motion
│   ├── 02_musetalk.ipynb         ← Best speed/quality balance ⭐
│   ├── 03_wav2lip.ipynb          ← Fastest, most accurate lip sync
│   ├── 04_latentsync.ipynb       ← ByteDance, highest visual fidelity
│   ├── 05_hallo2.ipynb           ← Most realistic, needs A10G GPU
│   ├── 06_tts_kokoro.ipynb       ← TTS only: fast English voice
│   ├── 07_tts_xtts2.ipynb        ← TTS only: voice cloning
│   └── 08_tts_piper.ipynb        ← TTS only: Hindi + regional langs
│
├── assets/
│   └── sample_doctor.jpg         ← Drop your doctor photo here
│
├── utils/
│   └── helpers.py                ← Shared utilities across notebooks
│
└── README.md
```

---

## Quick Start

### Option A — Google Colab (Recommended for testing)
1. Open any notebook from `notebooks/` in [Google Colab](https://colab.research.google.com)
2. Go to **Runtime → Change runtime type → T4 GPU**
3. Upload your doctor photo when prompted
4. Run all cells top to bottom
5. Download the output MP4 at the end

### Option B — AWS SageMaker
1. Create a SageMaker Notebook instance: `ml.g4dn.xlarge` (T4 GPU, ~$0.736/hr)
2. Upload this entire repo
3. Open any notebook and run all cells
4. Output videos saved to `/output/` folder

---

## Model Comparison

| Notebook | Model | Quality | Speed (60s video) | VRAM | Best For |
|----------|-------|---------|-------------------|------|----------|
| 01 | SadTalker | ⭐⭐⭐⭐ | ~3–4 min | 6 GB | Easy start, head movement |
| 02 | MuseTalk 1.5 | ⭐⭐⭐⭐⭐ | ~2 min | 8 GB | **Best overall ← start here** |
| 03 | Wav2Lip | ⭐⭐⭐ | ~1 min | 4 GB | Fastest, precise lip sync |
| 04 | LatentSync | ⭐⭐⭐⭐⭐ | ~5–8 min | 12 GB | Highest fidelity, slow |
| 05 | Hallo2 | ⭐⭐⭐⭐⭐ | ~4–6 min | 12 GB | Most realistic, needs A10G |
| 06 | Kokoro TTS | —  | <1 s/utt | 2 GB | English TTS only |
| 07 | XTTS-v2 | — | 2–3 s/utt | 4 GB | Voice cloning |
| 08 | Piper TTS | — | <0.5 s/utt | CPU | Hindi/regional |

---

## Sample Script (Patient Update)

```
Hello Mr. Sharma,

I am Dr. Mehta. I reviewed your blood pressure readings from Monday 
and they look much better than last week. Your medication is working well.

Please continue taking one tablet every morning after breakfast. 
Do not skip even if you feel fine.

Come in for your follow-up on the 15th. If you feel any dizziness 
or chest tightness before that, please call the clinic immediately.

Take care and rest well. Goodbye.
```

---

## Notes
- All models are **open-source** and **free to use**
- Colab free tier (T4 GPU) works for notebooks 01, 02, 03, 06, 07, 08
- Notebooks 04 and 05 need **Colab Pro** (A100) or SageMaker `ml.g5.xlarge`
- Output videos are saved as `output_<model>.mp4` in the working directory
