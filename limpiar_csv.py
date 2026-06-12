import pandas as pd
import os

carpeta = input("Ingrese la ruta de la carpeta a utilizar: ")

if os.path.exists(carpeta):
    print("Carpeta localizada con exito.")

    print(os.listdir(carpeta))

    for archivo in os.listdir(carpeta):

        if archivo.endswith(".csv"):
            print(f"Procesando el archivo: {(archivo)}")

            ruta = os.path.join(carpeta, archivo)

            df = pd.read_csv(ruta)

            df = df.drop_duplicates()

            df = df.dropna()

            nombre_salida = archivo.replace(".csv", "_clean.csv")
            
            df.to_csv(nombre_salida, index=False)

            mensaje = "Se ha guardado el csv sin errores correctamente"
            
            print(mensaje)
else:
    print("La carpeta no existe o se ingreso una ruta erronea.")
    exit()


    