import pandas as pd
import glob
import os
import tkinter as tk
from tkinter import ttk, messagebox

def buscar_codigo():
    codigo = entry_codigo.get().strip()
    if not codigo:
        messagebox.showwarning("Aviso", "Por favor ingresa un código.")
        return
    
    resultados_text.delete("1.0", tk.END) 
    
    carpeta = "data"
    archivos = glob.glob(os.path.join(carpeta, "*.xlsx"))
    
    encontrado = False
    for archivo in archivos:
        if os.path.basename(archivo).startswith("~$"):
            continue
        
        try:
            df = pd.read_excel(archivo)
            # Buscar coincidencias en todo el Excel
            coincidencias = df[df.apply(lambda row: row.astype(str).str.contains(codigo).any(), axis=1)]
            if not coincidencias.empty:
                encontrado = True
                resultados_text.insert(tk.END, f"\nArchivo: {archivo}\n")
                # Mostrar solo las primeras 8 columnas y saltar vacías
                for fila in coincidencias.values:
                    # Si hay vacios los filtra
                    fila_filtrada = [str(x) for x in fila[:8] if pd.notna(x) and str(x).strip() != ""]
                    if fila_filtrada:  
                        resultados_text.insert(tk.END, " | ".join(fila_filtrada) + "\n")
                resultados_text.insert(tk.END, "-"*50 + "\n")
        except Exception as e:
            resultados_text.insert(tk.END, f"Error leyendo {archivo}: {e}\n")
    
    if not encontrado:
        resultados_text.insert(tk.END, f"No se encontró el código {codigo} en ningún archivo.\n")

ventana = tk.Tk()
ventana.title("Charles")

# Campo de entrada de datos
label_codigo = ttk.Label(ventana, text="Ingresa el código:")
label_codigo.pack(pady=5)

entry_codigo = ttk.Entry(ventana, width=30)
entry_codigo.pack(pady=5)

# Botón de búsqueda
btn_buscar = ttk.Button(ventana, text="Buscar", command=buscar_codigo)
btn_buscar.pack(pady=10)

# Cuadro de texto para resultados
resultados_text = tk.Text(ventana, width=100, height=30)
resultados_text.pack(pady=10)

ventana.mainloop()
