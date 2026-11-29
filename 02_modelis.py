import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Modelis nolasa tīrus datus no faila "tirs.csv".
df = pd.read_csv("tirs.csv")

# Izmanto katras valsts datus kopā izņemot "World", jo to rindu dati ir daudzkārt lielāki nekā pārējo valstu dati, tāpēc tas izkropļotu modeļa precizitāti, kas balstās uz valstu vara ražošanu.
df = df[df["Entity"] != "World"]
df = df.sort_values(["Entity", "Year"])

# Aprēķina izmaiņu vara ražošanā kopš iepriekšējā gada un atcerās nākamā gada apjomu katrai valstij, pēc tam atmetot rindas ar tukšām vērtībām.
df["Change since last year"] = df.groupby("Entity")["Copper production"].diff()
df["nakamgad"] = df.groupby("Entity")["Copper production"].shift(-1)
df = df.dropna(subset=["Change since last year", "nakamgad"])

# 1, ja nākamgad saražos vairāk nekā šogad, citādi 0.
df["pieaugums"] = (df["nakamgad"] > df["Copper production"]).astype(int)

# Izvēlas kolonnas x, kuras modelis izmantos lai minētu kolonnu y.
X = df[["Year", "Copper production", "Change since last year"]]
y = df["pieaugums"]

# Sadala datu apjomu: 80% treniņam un 20% testēšanai.
Xtr, Xte, ytr, yte = train_test_split(
    X, y, test_size=0.2, random_state=10)

# Modelis trenējas balstoties uz treniņdatiem.
modelis = DecisionTreeClassifier(max_depth=3)
modelis.fit(Xtr, ytr)

# Modelis paredz atbildi 0 vai 1 katram testam un tad aprēķina tā pareizību.
precizitate = accuracy_score(yte, modelis.predict(Xte))

# Bāzes līmenis: ja vienmēr minētu biežāko atbildi.
bazes_limenis = yte.value_counts(normalize=True).max()

# Rezultātu izvade.
print("Modeļa precizitāte:", round(precizitate, 3))
print("Bāzes līmenis:", round(bazes_limenis, 3))

svarigums = pd.Series(modelis.feature_importances_, index=X.columns)
print("2 svarīgākās kolonnas:")
print(svarigums.sort_values(ascending=False).head(2))
