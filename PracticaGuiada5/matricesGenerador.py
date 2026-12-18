
import numpy as np
import os

# =====================================
# CONFIGURACION
# =====================================

# CAMBIA AQUI EL TAMAÑO DE LAS MATRICES
N = 1000

# Carpeta donde se guardaran las matrices
carpeta = "matrices_generadas"
os.makedirs(carpeta, exist_ok=True)

# =====================================
# GENERACION DE MATRICES
# =====================================

print("Generando matrices...")

# Matrices cuadradas con numeros aleatorios
# enteros entre 0 y 9
A = np.random.randint(0, 10, size=(N, N))
B = np.random.randint(0, 10, size=(N, N))

# =====================================
# GUARDAR MATRICES
# =====================================

np.save(os.path.join(carpeta, "matriz_A.npy"), A)
np.save(os.path.join(carpeta, "matriz_B.npy"), B)

print("Matrices guardadas correctamente.")

# =====================================
# MOSTRAR INFORMACION
# =====================================

print(f"\nDimension de A: {A.shape}")
print(f"Dimension de B: {B.shape}")

#print("\nPrimeros 5x5 elementos de A:")
#print(A[:5, :5])

#print("\nPrimeros 5x5 elementos de B:")
#print(B[:5, :5])

print("\nUbicacion de los archivos:")
print(os.path.abspath(carpeta))
