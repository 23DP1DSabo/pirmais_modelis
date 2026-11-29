import pandas as pd

# Nolasa datu kopu no CSV faila.
df = pd.read_csv("dati/copper-production.csv")

# Saglabā sākotnējo rindu skaitu, lai beigās varētu parādīt, cik tika izmestas.
rindas_sakuma = len(df)

# Noņem atstarpes ap valstu nosaukumiem un izlabo burtu lielumu, jo datos ir nosaukumi kā "  Albania ", "ZIMBABWE" un "argentina", kuriem jābūt formatētiem vienādi ar lielajiem pirmiem burtiem un bez atstarpēm.
df["Entity"] = df["Entity"].str.strip().str.title()

# Noņem atstarpes un pārvērš valstu kodus lielajos burtos, jo daži kodi ir rakstīti kā "tur" vai "mmr", nevis "TUR", "MMR".
df["Code"] = df["Code"].str.strip().str.upper()

# Pārvērš gadu un ražošanas apjomu skaitļos, jo pandas šīs kolonnas nolasīja kā tekstu.
# Vērtības, kas nav parasti skaitļi (piemēram: "'74", "1987-01-01", "11 500", "unknown", "-", ".."), kļūst tukšas.
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Copper production"] = pd.to_numeric(df["Copper production"], errors="coerce")

# Izmet rindas bez derīga gada.
pirms = len(df)
df = df.dropna(subset=["Year"])
izmestas_gads = pirms - len(df)

# Izmet rindas bez derīga ražošanas apjoma.
# To neaizpilda ar mediānu, jo izdomāta vērtība ietekmētu modeļa precizitāti.
pirms = len(df)
df = df.dropna(subset=["Copper production"])
izmestas_apjoms = pirms - len(df)

# Izmet neiespējamus gadus (piem., 0 vai 2099), jo dati var aptvert tikai laiku no 1900. gada līdz mūsdienām.
pirms = len(df)
df = df[(df["Year"] >= 1900) & (df["Year"] <= 2026)]
izmestas_gada_robezas = pirms - len(df)

# Izmet negatīvas vērtības, jo valsts nevar saražot mazāk par nulli tonnu vara.
pirms = len(df)
df = df[df["Copper production"] >= 0]
izmestas_negativas = pirms - len(df)

# Izmet duplikātus, jo tie lieki ietekmētu modeļa precizitāti.
pirms = len(df)
df = df.drop_duplicates()
izmestas_dublikati = pirms - len(df)

# Ja vienai valstij tajā pašā gadā ir divas dažādas vērtības, atstāj tikai pirmo, jo katrai valstij vienā gadā var būt tikai viens ražošanas apjoms.
pirms = len(df)
df = df.drop_duplicates(subset=["Entity", "Year"])
izmestas_tas_pats_gads = pirms - len(df)

# Pārvēršot skaitļos, gadi kļuva par decimālskaitļiem (piem., 1970.0), tāpēc tos pārvērš atpakaļ veselos skaitļos.
df["Year"] = df["Year"].astype(int)

# Saglabā iztīrītos datus jaunā failā ar nosaukumu "tirs.csv".
df.to_csv("tirs.csv", index=False)

# Izvada tīrīšanas rezultātu un nepieciešamos datus.
izmestas_kopa = (izmestas_gads + izmestas_apjoms + izmestas_gada_robezas
                 + izmestas_negativas + izmestas_dublikati + izmestas_tas_pats_gads)

print("Rindu skaits sākumā:", rindas_sakuma)
print("Rindu skaits beigās:", len(df))
print("Kopā izmestas ", izmestas_kopa, " rindas tādu iemeslu dēļ:")
print("- trūkst gada vai tas nav nolasāms:", izmestas_gads)
print("- trūkst ražošanas apjoma vai tas nav nolasāms:", izmestas_apjoms)
print("- gads ārpus 1900-2026:", izmestas_gada_robezas)
print("- negatīvs ražošanas apjoms:", izmestas_negativas)
print("- dublikāti:", izmestas_dublikati)
print("- otra vērtība tai pašai valstij un gadam:", izmestas_tas_pats_gads)
