# Tiny Empires Shorts pipeline

Clay-diorama YouTube Shorts (1080x1920, 20-30 s) with hook + voice from frame one.

- `spec.py`: scripts for every Short (caption, spoken text, on-screen labels, image prompts that change on key words)
- `voice.py WORK [names]`: narration (Kokoro, bm_george) and word timing (faster-whisper)
- `images.py WORK [names]`: SDXL-Turbo scenes, CLIP picks the best of 3, Real-ESRGAN x2 upscale
- `render.py WORK name OUTDIR`: renders the Short (music, sound effects, captions, labels)

WORK needs `voices/kokoro-v1.0.onnx`, `voices/voices-v1.0.bin` and `models_esr/RealESRGAN_x2plus.pth`.
Finished videos are in `videos/shorts/`.
