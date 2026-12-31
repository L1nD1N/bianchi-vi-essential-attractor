# Contributions and source notices

**L1nD1N** set the research direction, commissioned the work and controls its dissemination. **OpenAI Codex (AI co-author)** is credited alongside L1nD1N in the manuscript and citation record.

| Contributor | Role in this work |
|---|---|
| OpenAI Codex and its parallel agents | Designed the proof strategy, developed the compact family of late rays, proved projective steering, finite folding and recovery of transition chords, and derived the individual and essential results. Implemented the Lean proofs and coordinate checks, wrote the paper, and ran the verification and reproducibility checks. Separate agents reviewed the geometry, measure arguments, quantifiers and literature. |
| Claude Opus 5.6, Anthropic | Reviewed the projective construction, the role of a moving observation window, the distinction between individual and full-family conclusions, and the change of variables for the contact application. |
| Gemini Neon, Google | Reviewed the proof outline with particular attention to neighborhood avoidance, the limiting family, the order of quantifiers, orientation of reflections and transverse drift. |

The AI byline and credits describe work performed. No model or provider is represented as an independent human referee or as endorsing these claims.

## Reused material

- The 219 Lean source files under `Proof/BianchiZero`, `Proof/BianchiPast`, `Proof/BianchiAttractor`, `Proof/Bianchi32` and their two top-level umbrella modules come from [the preceding study, revision 54ac7be3f772](https://github.com/L1nD1N/bianchi-vi-mixed-transitions/tree/54ac7be3f7720158db31ca5813ad722d81b4747c/Proof). See its [contributor record](https://github.com/L1nD1N/bianchi-vi-mixed-transitions/blob/54ac7be3f7720158db31ca5813ad722d81b4747c/CONTRIBUTORS.md). The Lake configuration and audit scripts were adapted from that study. The mathematical manuscript is new.
- The [MIT license](LICENSE), [attractor notice](UPSTREAM-ATTRACTOR-LICENSE) and [earlier MIT notice](UPSTREAM-MIT.txt) retain the applicable code notices. The [source inventory](evidence/upstream.json) lists the exact Lean file digests.
- The new Lean modules under [Bianchi51](Proof/Bianchi51) and the original scripts use MIT. Original prose, manuscript and figure use [CC BY 4.0](LICENSE-TEXT.md).
- Mathlib and the other Lake packages are pinned external dependencies distributed separately under their own licenses. The verification tools and TeX engine are external programs. The figure embeds subsets of Bitstream Vera supplied by ReportLab under the [Bitstream Vera notice](licenses/Bitstream-Vera.txt).
- The HHW and Cao equations were transcribed from the cited papers and checked algebraically. No code from Cao's repository is incorporated.
