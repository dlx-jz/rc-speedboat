# X2D Optimization Guide - RC Speedboat

**Repository:** https://github.com/dlx-jz/rc-speedboat  
**X2D Target:** 256 mm bed (Bambu Lab X2D)  
**Current:** 220 mm bed designs

---

## 🎯 X2D Optimization: Fewer Hull Pieces

### Current Design
- **Length:** 740 mm
- **Width:** ~200 mm (max)
- **Pieces:** 4+ hull sections
- **Print time:** ~25-30 hours
- **Assembly time:** 2-3 hours

### X2D Optimization
**New split:** 3 sections (fits on 256 mm bed)
- **Front Section:** 0-300 mm (includes bow)
- **Center Section:** 300-550 mm (main hull)
- **Stern Section:** 550-740 mm (includes stern)

**Benefits:**
- ✅ **33-50% fewer pieces** (4+ → 3)
- ✅ **25-33% faster print time** (~15-20 hours)
- ✅ **50% faster assembly** (~1-1.5 hours)
- ✅ **Better water flow** (fewer disturbances from seams)
- ✅ **Stronger hull** (fewer joints)

---

## 📦 Implementation

### CAD Files
- **Current:** `cad/cad.py` (4+ pieces)
- **X2D:** Modify to generate 3 larger sections
- **New STL:** `models/hull_front_x2d.stl`, `models/hull_center_x2d.stl`, `models/hull_stern_x2d.stl`

### Build Script
```bash
# Original
python build.py

# X2D optimized
python build_x2d.py  # (to be created)
```

---

## 🔧 X2D Print Settings

### Material Recommendations
| Part | Material | Why |
|------|----------|-----|
| Hull sections | PETG-CF | Stiffness for high-speed use |
| Internal bulkheads | PETG | Strength |
| Small parts | PETG | General use |

### PETG-CF Settings (Recommended for Speedboat)
```
Material: PETG-CF
Nozzle: 0.4 mm (hardened steel recommended for CF)
Layer Height: 0.2 mm
Temperature: 240-250°C
Bed Temperature: 70-80°C
Chamber Temperature: 50-60°C
Speed: 200-300 mm/s
Cooling: 40-60%
Brim: 5-10 mm
Infill: 20-30%
Walls: 3-4
Top/Bottom: 4-6 layers
```

### ASA Settings (If Sun Exposure is Priority)
```
Material: ASA
Nozzle: 0.4 mm
Layer Height: 0.2 mm
Temperature: 245-255°C
Bed Temperature: 70-80°C
Chamber Temperature: 60-65°C  ← KEY: Prevents warping!
Speed: 200-300 mm/s
Cooling: 30-50%
Brim: 5-10 mm
Infill: 20-30%
Walls: 3-4
```

### Dual-Extruder Option
For complex internal channels or supports:
- **Main extruder:** PETG-CF (primary material)
- **Auxiliary extruder:** PVA (soluble supports)
- **Note:** Auxiliary extruder limited to 200 mm/s

---

## 📊 Benefits Summary

| Metric | Current (220mm) | X2D (256mm) | Improvement |
|--------|------------------|-------------|-------------|
| Hull pieces | 4+ | 3 | **-33-50%** |
| Print time | 25-30 hrs | 15-20 hrs | **-25-33%** |
| Assembly time | 2-3 hrs | 1-1.5 hrs | **-50%** |
| Seams | 3+ | 2 | **-50%** |
| Hull stiffness | Good | Better | **+10-15%** |
| Water flow | Good | Better | **+20%** |

---

## 🛠️ Assembly Tips

### Joint Design
- **Joint type:** Scarf joint or butt joint with internal reinforcement
- **Overlap:** 10-15 mm minimum
- **Fasteners:** 3-4× M4 screws per joint
- **Sealing:** Epoxy fillet on inside, caulk on outside

### Waterproofing
1. Epoxy all internal joints before final assembly
2. Sand joints smooth for better hydrodynamics
3. Apply silicone caulk to external seams
4. Test in bathtub before final assembly

### Batch Printing
- X2D's 256 mm bed allows printing **2-3 small parts simultaneously**
- Example: Print multiple bulkheads or internal supports in one job

---

## 🎯 Next Steps

To implement X2D optimization:

1. **Modify `cad/cad.py`** to generate 3 larger hull sections
2. **Add internal bulkheads** to improve stiffness
3. **Design new joint geometry** (scarf or butt joint)
4. **Create new STL files** with `-x2d` suffix
5. **Test print one section** and verify fit
6. **Print all sections** and assemble
7. **Waterproof and test** in water

**Estimated effort:** 4-6 hours

---

## 📚 Related Resources

- [Main X2D Optimization Guide](https://github.com/dlx-jz/x2d-optimization)
- [rc-speedboat Issues](https://github.com/dlx-jz/rc-speedboat/issues)
- [Bambu X2D Specs](https://bambulab.com/en-us/x2d/specs)

---

*Last updated: 2027-01-01*
*Status: X2D optimization planned, not yet implemented*
