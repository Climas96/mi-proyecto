from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# 1. Datos: medidas de 150 flores de 3 especies
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42, stratify=iris.target
)

# 2. Entrenar con el 80 %
modelo = RandomForestClassifier(random_state=42)
modelo.fit(X_train, y_train)

# 3. Evaluar con el 20 % que no ha visto
print(f"Precisión: {modelo.score(X_test, y_test):.0%}")

# 4. Predecir una flor nueva (medidas en cm)
flor = [[5.1, 3.5, 1.4, 0.2]]
especie = modelo.predict(flor)[0]
print("Especie:", iris.target_names[especie])