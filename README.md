# E13 | Participant Instructions (v1)

13 original instrumental excerpts, each 20 seconds followed by 15 seconds of digital silence. Total: 455 seconds (7:35). Some may feel uncomfortable; participate voluntarily, choose a comfortable volume, and stop if desired. This is an exploratory listening exercise, not a clinical or psychological assessment.

## Steps

1. Open `E13_Listener.html` in a desktop browser (Chrome, Firefox, Safari, Edge). Select the original `E13_Steganographic.wav`. The local browser plays the file and verifies its hidden labels without showing them. Nothing is sent to a server. If your mobile file preview cannot run JavaScript, use a desktop browser or the manual instructions below.
2. Listen once, in order. During each silent interval, record free-text impressions of the emotion you personally felt. Optionally note what the music seemed to express, intensity (0-10), pleasantness (-5 to +5), and activation (0-10). Don't read candidate labels yet. Do not change volume between intervals if possible. Export the initial CSV before continuing.
3. Use the "Lock initial responses and decode labels" button. For each interval, two candidate emotions appear in randomized order, with no indicator of which is intended. Rate how closely each matches your initial felt experience (0-10), choose A, B, Both, Neither, or Unsure, and export the completed CSV. Indicate any replays after decoding. You may leave any response blank.
4. Send the response CSVs to the organizer; use a non-identifying participant code if requested. The organizer should keep the intended/decoy answer key separate until data collection is complete.

## Manual alternative

Play the original WAV using any player and fill the included response CSV (`E13_response_template.csv`) without inspecting labels. Then run:

```
python3 decode_e13.py E13_Steganographic.wav --csv decoded_pairs.csv
```

Python 3, no third-party packages. On Windows, `py -3` may replace `python3`. Record both candidate ratings in the response CSV.

The encoded WAV uses PCM sample LSBs, not spoken or subliminal words. Keep it bit-exact; do not transcode, resample, normalize, or use MP3/AAC for decoding. Sharing as a file or ZIP is preferred. The clean MP3, if supplied, is for listening only.

## Protocol

48 kHz stereo 16-bit PCM. Each section contains identical UTF-8 JSON label pairs at seconds 1, 8 and 15 of its music. The bytes are encoded MSB-first, one bit in each successive left-channel sample's least significant bit. Header: ASCII `E13v1`, 2-byte unsigned big-endian payload length, payload, 4-byte big-endian CRC-32. The JSON has `n` (1-based interval), `a` and `b` (labels). No true/decoy flag appears in the payload. CRC checks corruption, not authenticity or secrecy. The organizer retains a separate answer key. Labels are hidden, not encrypted. This is an honor-system blind protocol; the HTML does not enforce blinding against a participant inspecting or independently decoding the file.

## Background

Study inspiration: Cowen et al., PNAS (2020), doi:[10.1073/pnas.1910704117](https://doi.org/10.1073/pnas.1910704117). The original synthesized excerpts are not the original study stimuli or independently validated emotional triggers. A participant can feel emotions different from the composer's intent; target agreement is not a correctness score. Fixed ordering and one exemplar per category limit inference.
