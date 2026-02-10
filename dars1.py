def qaytim_hisobla(narx, tolangan):
    if tolangan < narx:
        return f"Pul yetarli emas!"
    else:
        return f"{tolangan - narx} so'm"

print(qaytim_hisobla(1500, 10000))


def reyting_tahlili(baholar):
    return {
        "ortalama": round(sum(baholar) / len(baholar), 2),
        "eng_yuqori": max(baholar),
        "eng_past": min(baholar),
        "a_soni": len([b for b in baholar if 86 <= b <= 100])
    }

baholar = [56, 89, 100, 75, 90, 86]
natija = reyting_tahlili(baholar)
print(natija)