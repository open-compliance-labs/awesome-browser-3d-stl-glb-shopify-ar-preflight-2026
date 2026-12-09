#!/usr/bin/env python3
"""Zero-dependency 3D print (FDM/Resin STL) & Shopify/Apple AR (GLB/USDZ) preflight CLI."""
import argparse
import json

SPECS = {
    "fdm-stl": {"max_tris": 500000, "min_wall_mm": 1.2, "max_mb": 40.0, "bpt": 50},
    "resin-sla": {"max_tris": 800000, "min_wall_mm": 0.8, "max_mb": 60.0, "bpt": 50},
    "shopify-glb": {"max_tris": 100000, "min_wall_mm": 0.5, "max_mb": 15.0, "bpt": 38},
    "apple-usdz": {"max_tris": 100000, "min_wall_mm": 0.5, "max_mb": 15.0, "bpt": 44},
}


def main() -> None:
    p = argparse.ArgumentParser(description="Validate 3D mesh printability and Shopify/iOS AR specs.")
    p.add_argument("--target", choices=sorted(SPECS.keys()), default="shopify-glb")
    p.add_argument("--triangles", type=int, required=True)
    p.add_argument("--wall-mm", type=float, default=1.6)
    p.add_argument("--texture-mb", type=float, default=2.4)
    args = p.parse_args()

    spec = SPECS[args.target]
    tex = 0.0 if args.target in ("fdm-stl", "resin-sla") else max(0.0, args.texture_mb)
    est_mb = round((args.triangles * spec["bpt"]) / (1024 * 1024) + tex, 2)
    report = {
        "target": args.target,
        "triangles": args.triangles,
        "wall_mm": args.wall_mm,
        "estimated_mb": est_mb,
        "triangles_pass": args.triangles <= spec["max_tris"],
        "wall_pass": args.wall_mm >= spec["min_wall_mm"],
        "payload_pass": est_mb <= spec["max_mb"],
        "overall_pass": (
            args.triangles <= spec["max_tris"]
            and args.wall_mm >= spec["min_wall_mm"]
            and est_mb <= spec["max_mb"]
        ),
        "reference": "https://photo3d.org/free-tools",
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
