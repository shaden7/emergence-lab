"""Recompute the miss-cost pilot summary (validity control and pre-stated classification) from raw runs."""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent
ref_dir = here.parent / "2026-12-05-uipt-cache-budget-pilot" / "runs"
S = ("n_vertices", "n_edges", "n_triangles", "peel_steps", "free_fill_steps", "total_peel_steps",
     "boundary_length", "open_holes")
out = {"control": {}, "rows": []}
for i in (1, 22):
    refs = {b: json.loads((ref_dir / f"r20_i{i:03d}_b{b}.json").read_text())["passes"][0] for b in (64, 4096)}
    runs = [json.loads((here / "runs" / f"r20_i{i:03d}_b{b}_gc{g}.json").read_text())
            for b in (64, 4096) for g in ("on", "off")]
    ok = all(r["outcome"] == "ok" for r in runs)
    struct = {tuple(r[f] for f in S) for r in runs}
    ok &= struct == {tuple(refs[64][f] for f in S)}
    ok &= all(r["builds"] == r["cache_misses"] == r["cumulative_calls"] == refs[r["budget_mib"]]["builds"] for r in runs)
    out["control"][f"i{i}"] = "PASS" if ok else "FAIL"
    for b in (64, 4096):
        on = next(r for r in runs if r["budget_mib"] == b and r["gc_mode"] == "on")
        off = next(r for r in runs if r["budget_mib"] == b and r["gc_mode"] == "off")
        X = on["wall_s"] - on["builder_net_s"]
        book = on["cumulative_net_s"] + on["other_miss_net_s"]
        saved = on["wall_s"] - off["wall_s"]
        flags = {"bookkeeping": book >= 0.5 * X,
                 "gc": on["gc_s"] >= 0.5 * X and saved >= 0.5 * on["gc_s"],
                 "outside": on["outside_net_s"] >= 0.5 * X}
        hit = [k for k, v in flags.items() if v]
        cls = hit[0] + "-dominated" if len(hit) == 1 and ok else "mixed/undetermined"
        out["rows"].append({"index": i, "budget_mib": b, "wall_on_s": round(on["wall_s"], 1),
            "wall_off_s": round(off["wall_s"], 1), "builder_s": round(on["builder_net_s"], 1),
            "X_s": round(X, 1), "cumulative_s": round(on["cumulative_net_s"], 1),
            "other_miss_s": round(on["other_miss_net_s"], 1), "gc_s": round(on["gc_s"], 1),
            "outside_s": round(on["outside_net_s"], 1), "bookkeeping_frac_X": round(book / X, 2),
            "gc_frac_X": round(on["gc_s"] / X, 2), "outside_frac_X": round(on["outside_net_s"] / X, 2),
            "gc_off_saving_s": round(saved, 1), "cumulative_over_builder": round(on["cumulative_net_s"] / on["builder_net_s"], 2),
            "gc_collections_on": on["gc_collections"], "peak_rss_mib_on": round(on["peak_rss_mib"]),
            "peak_rss_mib_off": round(off["peak_rss_mib"]), "classification": cls})
print(json.dumps(out, indent=1))
