# Awesome Browser 3D Model Tools, STL Print & Shopify AR GLB Preflight Reference (2026)

A curated, zero-upload engineering reference for 3D printing manifold checks (Bambu Studio / PrusaSlicer / Cura / Resin SLA), Shopify AR GLB 15 MB payload compliance, Apple USDZ Quick Look packaging, and browser-local mesh inspection — backed by dual-date official specifications and a standalone Python preflight validator (`check_3d_print_ar_spec.py`).

## Sourced 3D Mesh, Print & AR Specifications (Verified 2026-12-09)

| Standard / Specification | Key Numerical Thresholds | Primary Source & Dates |
| --- | --- | --- |
| **Khronos glTF 2.0 / GLB Binary** | Self-contained binary mesh + PBR textures; right-handed Y-up meters for web, Blender, Unity, and Unreal. | [Khronos glTF 2.0 Spec](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) (pub. 2017-06-05; verified 2026-12-09) |
| **Shopify 3D & AR Media Spec** | Max `<=15 MB` GLB payload (`<=4 MB` recommended for mobile 4G), `<=100,000` triangles, and `<=2K` PBR maps. | [Shopify 3D Models Guide](https://help.shopify.com/en/manual/products/product-media/3d-models) (pub. 2020-03-01; verified 2026-12-09) |
| **ISO/ASTM 52915 Additive & STL** | Watertight closed manifold triangles in millimeters; FDM prints require `>=1.2 mm` walls (Resin SLA `>=0.8 mm`) and flat bed contact. | [ISO/ASTM 52915 Standard](https://www.iso.org/standard/74640.html) (pub. 2020-04-01; verified 2026-12-09) |
| **3MF Consortium Core Spec 1.3** | ZIP-based XML container carrying explicit mm units, multi-color plates, and metadata for Bambu/Prusa slicers. | [3MF Core Specification](https://3mf.io/specification/) (pub. 2023-07-12; verified 2026-12-09) |
| **Apple USDZ & AR Quick Look** | Uncompressed zip archive of OpenUSD assets in meters/cm for zero-app iOS Safari AR preview (`<=15 MB`). | [Apple AR Quick Look Docs](https://developer.apple.com/augmented-reality/quick-look/) (pub. 2018-06-04; verified 2026-12-09) |
| **OpenUSD PBR & Real-World Scale** | Power-of-two UV maps (`1024`/`2048 px`) and verified bounding boxes prevent 1000x mm-to-m slicer scale traps. | [Alliance for OpenUSD Spec](https://openusd.org/release/spec_usdpreviewsurface.html) (pub. 2019-08-01; verified 2026-12-09) |

## Zero-Upload Browser-Local Free 3D Utilities (50+ Tools)

All utilities below process meshes and textures strictly inside browser RAM (0 bytes uploaded, 0 credits):

- **Full Free 3D Tools Hub & Instant Preflight Estimator**: [https://photo3d.org/free-tools](https://photo3d.org/free-tools)
- **Free GLB / glTF Inspector**: [https://photo3d.org/free-tools/glb-inspector](https://photo3d.org/free-tools/glb-inspector)
- **Free 3D Model Viewer Online (GLB/STL/OBJ/3MF/FBX)**: [https://photo3d.org/free-tools/3d-model-viewer](https://photo3d.org/free-tools/3d-model-viewer)
- **Free Print Readiness & Watertight Checker**: [https://photo3d.org/free-tools/print-readiness-checker](https://photo3d.org/free-tools/print-readiness-checker)
- **Free Model Scale Calculator (mm / inches)**: [https://photo3d.org/free-tools/model-scale-calculator](https://photo3d.org/free-tools/model-scale-calculator)
- **Free Texture Size Checker (1K/2K/4K PBR)**: [https://photo3d.org/free-tools/texture-size-checker](https://photo3d.org/free-tools/texture-size-checker)
- **Free 3D Format Converter (GLB / STL / OBJ / 3MF)**: [https://photo3d.org/free-tools/3d-format-converter](https://photo3d.org/free-tools/3d-format-converter)
- **Free 3MF to STL Converter**: [https://photo3d.org/free-tools/3mf-to-stl](https://photo3d.org/free-tools/3mf-to-stl)
- **Free GLB to STL Converter**: [https://photo3d.org/free-tools/glb-to-stl](https://photo3d.org/free-tools/glb-to-stl)
- **Free Watertight STL Manifold Checker**: [https://photo3d.org/tools/photo-to-watertight-stl-checker](https://photo3d.org/tools/photo-to-watertight-stl-checker)

## Commercial Photo-to-3D Workflows (Watertight STL & Shopify AR GLB)

- **Photo3D Studio Home**: [https://photo3d.org/](https://photo3d.org/)
- **AI 3D Model Generator**: [https://photo3d.org/ai-3d-model-generator](https://photo3d.org/ai-3d-model-generator)
- **Image to 3D Model Online**: [https://photo3d.org/image-to-3d-model-free](https://photo3d.org/image-to-3d-model-free)
- **Product Photo to Shopify GLB & USDZ**: [https://photo3d.org/product-photo-to-glb-shopify-3d-viewer](https://photo3d.org/product-photo-to-glb-shopify-3d-viewer)
- **Bambu Studio & PrusaSlicer Photo-to-STL Guide**: [https://photo3d.org/bambu-studio-prusaslicer-photo-to-stl](https://photo3d.org/bambu-studio-prusaslicer-photo-to-stl)

## Included Zero-Dependency CLI Validator (`check_3d_print_ar_spec.py`)

```bash
python3 check_3d_print_ar_spec.py --target shopify-glb --triangles 65000 --wall-mm 2.0 --texture-mb 2.4
```

## License

MIT License — open reference with optional attribution.
