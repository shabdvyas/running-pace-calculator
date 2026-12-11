"""Running Pace Calculator - pace, speed and finish-time predictions.
Stdlib only. Run: python3 running_pace_calculator.py [--demo]
"""
import sys

def fmt(mins):
    m = int(mins); s = int(round((mins - m) * 60))
    if s == 60: m += 1; s = 0
    return f"{m}:{s:02d}"

def pace(distance_km, time_min):
    return time_min / distance_km  # min per km

def predict(pace_min_km, target_km):
    return pace_min_km * target_km

def demo():
    p = pace(5, 30)
    print(f"\n🏃 5 km in 30 min → pace {fmt(p)} min/km, speed {5/0.5:.1f} km/h")
    print(f"  10 km at this pace: {fmt(predict(p, 10))}  |  Half marathon (21.1 km): {fmt(predict(p, 21.1))}")
    print("Demo: 5 km in 30 minutes")

def main():
    if "--demo" in sys.argv:
        demo(); return
    try:
        d = float(input("Distance run (km): "))
        t = float(input("Time taken (minutes): "))
        if d <= 0 or t <= 0: raise ValueError
        p = pace(d, t)
        print(f"\n🏃 Pace: {fmt(p)} min/km | Speed: {d/(t/60):.2f} km/h")
        for name, dist in [("5K", 5), ("10K", 10), ("Half marathon", 21.0975), ("Marathon", 42.195)]:
            print(f"  {name:<14} at this pace: {fmt(predict(p, dist))}")
    except ValueError:
        print("Enter positive numbers for distance and time.")

if __name__ == "__main__":
    main()
