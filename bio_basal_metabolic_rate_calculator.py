# Mifflin-St Jeor: men 10W+6.25H-5A+5 ; women 10W+6.25H-5A-161 (kg, cm, years)
ACTIVITY={"sedentary":1.2,"light":1.375,"moderate":1.55,"active":1.725,"athlete":1.9}
def bmr(sex,w,h,age):
    base=10*w+6.25*h-5*age
    return base+5 if sex=="male" else base-161
def tdee(sex,w,h,age,activity): return bmr(sex,w,h,age)*ACTIVITY[activity]
def bmi(w,h): return w/(h/100)**2
def bmi_category(v):
    if v<18.5: return "underweight"
    if v<25: return "healthy range"
    if v<30: return "overweight"
    return "obese range"
def protein_range_g(w): return (round(1.2*w),round(2.0*w))
def main():
    for sex,w,h,a,act in [("male",70,175,30,"moderate"),("female",60,165,28,"light"),("male",55,168,17,"active")]:
        print(f"{sex} {w}kg {h}cm age {a} ({act}): BMR={bmr(sex,w,h,a):.0f} kcal  TDEE={tdee(sex,w,h,a,act):.0f} kcal  BMI={bmi(w,h):.1f} ({bmi_category(bmi(w,h))})  protein={protein_range_g(w)} g/day")
    assert abs(bmr("male",70,175,30)-1648.75)<1e-9
    assert bmi_category(22)=="healthy range" and tdee("male",70,175,30,"active")>bmr("male",70,175,30)
    print("Self-check passed.")
if __name__=="__main__": main()
