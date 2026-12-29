# Vectors and matrices

Read the [twelve frames from the approved eigenvector film](vector-matrix.png) left to right by row. The middle frames show how parts leave the original tip and meet again. Use the same visual language for a flat diagram or a 3D view.

## Keep the geometry legible

- Use a black field, flat single-color arrows with small tips, a shared origin and a consistent screen-space stroke. A faint plane and short gray dashed projections can clarify depth. Clear them when the viewer can follow the parts. Keep lines away from symbols.
- The example uses cyan `#44C8EA` for the input, gold `#F7C260` for the result, and mint, violet and coral for the three components. Keep each component's color through the matching equation term. Adapt the number of colors to the operation. In a large matrix, highlight only the active entries.
- Move the camera just enough to separate overlapping directions. Hold the scale and orientation steady during length comparisons. Ease starts and stops without overshoot. Use one clock for geometry, projection guides and attached labels.

## Split a vector and bring it back together

1. **Establish the whole.** Keep the tail anchored. Start the component tips at the original tip and slide them to their computed projections, leaving the input visible for comparison. In the 3D example, separate the vertical component and the in-plane remainder first. Split that remainder into two directions, reusing the gray arrow so a duplicate never lingers.
2. **Transform the parts.** Hold the separated pose briefly. For eigenvectors, scale each component along its eigenline and bring the corresponding multiplier in beside its tip. A negative factor reverses direction through zero. Suppress the arrowhead at zero length.
3. **Join head to tail.** Translate each arrow rigidly to the previous tip. Move an attached group together. Draw the resultant from the original tail to the last tip and hold that exact sum. For a simple reversal, return to the original vector. After a transformation, land on the transformed result.
4. **Resolve the diagram.** Once the sum is clear, shrink the intermediate arrowheads and fold the connecting path into the resultant with both endpoints fixed. Keep one clean tip. If the sum is zero, close the path at the origin and skip projection onto the zero vector. This fold is a visual transition after the calculation. Show the original again only when a comparison helps.

## Adapt the motion to matrices

- Keep entries aligned in a stable grid. Move a selected row, column or block out of its own position as one unit. Preserve its index, sign and order. Leave enough room for brackets. On recombination, move each part into its computed destination. Avoid replacing the whole matrix between operations.
- For a matrix–vector product, let each column become a vector weighted by the corresponding input entry. Join those vectors head to tail to obtain `Ax`. For additive matrix components, combine corresponding entries. For a product of factors, show the factors acting in the correct order, rightmost first on a column vector. Keep factorization distinct from addition.

## Reuse and verify

Copy the three files from `examples/eigenvectors/` together into the project. The [static scenes](../examples/eigenvectors/eigen_stills.py) and [animation](../examples/eigenvectors/eigen_film.py) share [the basis and camera poses](../examples/eigenvectors/eigenbasis.py). Use ManimCE with Cairo and Typst. Follow the main skill's still review before production. In the animation, `Geometry` supplies endpoints, `Lens` projects them, and `ArrowGlyph` keeps the silhouette clean.

The example uses a real symmetric matrix with an orthonormal eigenbasis. The coefficients change from `(2, 2, 2)` to `(4, 3, 1)`. Update the data, example assertions, labels and camera framing together. Use orthogonal projections only for an orthogonal basis. For a general invertible basis, solve for the coefficients. Check the reconstructed vector or matrix numerically against the intended operation.

Inspect the first split, the handoff to the individual components, each tip-to-tail contact and the final merge. Check neighboring frames for jumps, duplicate tips, accidental stretching during translation and grid lines crossing text.
