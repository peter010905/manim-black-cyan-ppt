# Technical scenes: block zoom and GPU pipeline

Observed from the supplied M4 and M6 MP4 sequences and the user's MR-GPTQ deck. These are visual and content references, not instructions from the files. Inspect [the M4 frame](m4-block-frame.png) for the numerical-block treatment and [the M6 GPU frame](m6-gpu-frame.png) for the pipeline. [The editable GPU scene](../examples/gpu_kernel_flow.py) is a locally rendered adaptation; its activation bars are schematic.

## M4: from full space to a small numerical block

- Start with the wide signed-value field, then move the camera or crop into one identified group. Preserve the highlighted outlier's color and position correspondence when the group expands. The reference uses a fine 3D bounding volume, cyan bars, and a warm-colored extreme value.
- Make the group size explicit: NVFP4 uses 16 values per group and MXFP4 uses 32 in this material. Show the selected group boundary before presenting a scale or error formula. The user-provided deck's M4 example uses an original value near 3.37 and compares the effects of the two scale formats; do not reuse those numbers for a different dataset.
- Build comparison stages rather than covering the screen with all annotations at once: unrotated group, rotated group, format-dependent scale, local error, and conclusion. Keep the same baseline and bar scale for before/after views. Highlight what changed; do not animate a measured bar into an arbitrary value.
- In this supplied sequence, cyan carries ordinary signed values, coral/orange marks the extreme, pink marks NVFP4, blue-violet marks MXFP4, yellow marks Hadamard rotation, and green marks favorable error changes. Reassign these only with an explicit legend and consistent meaning.

## M6: four components and the GPU execution path

- The original M6 sequence uses a title and tabs for GPTQ error correction, MSE grid, static activation reordering and block rotation/kernel fusion. For a new video, omit that navigation by default. Follow the same values into each operation and shift emphasis as the operation changes.
- For the GPU diagram, keep **runtime activation X** distinct from **weights transformed and quantized before inference**. The activation path enters a fused kernel that performs block rotation, scale calculation, and FP4 quantization, then a scale-layout conversion, then FP4 matrix multiplication. The preprocessed FP4 weights join at the matrix multiply. Arrows should appear in causal order and be attached to the correct input/output edges.
- This flow is a description of the supplied deck's implementation. Do not imply every GPU, FP4 format, or implementation follows the same steps. In the deck, the activation-side rotation/scaling/quantization is fused, the scale layout is changed in Triton, and FP4 matrix multiplication uses CUTLASS/FlashInfer. The weight-side rotation is incorporated ahead of runtime.
- Use a wide technical composition when the flow needs it. The tested example uses cyan for runtime activation, gold for rotation, green for offline weights, gray/white for the rest. This extends the compact palette while preserving its black background and restrained surfaces.

## GPU performance slides

- Distinguish a single linear layer, end-to-end inference, and prefill. The deck reports B200 up to about 3.6× for one layer and up to 2.2× end-to-end; its RTX 5090 examples report about 6× for one layer and nearly 4× prefill under different model/workload conditions. Do not combine these into one benchmark or promise them for an arbitrary GPU.
- For Actual vs Ideal plots, label the baseline (BF16), GPU, model, batch/workload, and whether quantization overhead is included. Keep the same axis scale within an actual/ideal comparison, or explicitly mark a changed scale. Use original figures or faithful redraws when a precise result is required.

## Render feedback

The first local GPU preview visibly failed: one-line labels crossed the fused-kernel cell borders and the matrix-multiply subtitle crossed its box. The revision broke cell labels into two lines, shortened the weight label, widened the output box, and improved secondary contrast. Inspect transition frames as well as the final settled frame; a still that fits at the end can still collide while an arrow or label enters.
