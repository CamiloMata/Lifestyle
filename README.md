# 🌙 Dashboard de Salud del Sueño y Estilo de Vida

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0%2B-red)
![Pandas](https://img.shields.io/badge/Pandas-Data-green)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-orange)

Este proyecto es una aplicación web interactiva construida con **Streamlit** que permite analizar y visualizar datos relacionados con la salud del sueño y el estilo de vida. El dashboard ofrece métricas clave (KPIs) y gráficos interactivos para entender la correlación entre la ocupación, el índice de masa corporal (BMI), la edad y la calidad del sueño.

## 👁️ Vista Previa

![Dashboard de Salud del Sueño y Estilo de Vida](overview.gif)

## 🚀 Características Principales

* **Filtros Interactivos:** Barra lateral para filtrar los datos por género (incluyendo una vista global).
* **KPIs en Tiempo Real:** Visualización inmediata de promedios de edad, duración del sueño, calidad del sueño y niveles de estrés.
* **Visualizaciones Avanzadas (Plotly):**
    * 💤 **Gráfico de Barras:** Duración del sueño por ocupación.
    * ⚖️ **Gráfico de Donas:** Distribución de categorías de BMI.
    * 📈 **Gráfico de Líneas:** Tendencia de trastornos del sueño a través de la edad.
    * 🎂 **Histograma:** Distribución de frecuencia de edades.
* **Explorador de Datos:** Tabla interactiva con los datos crudos ordenados por edad.

## 📂 Estructura del Proyecto

El repositorio consta de los siguientes archivos principales:

* `lifestyle.py`: El código fuente principal de la aplicación Streamlit.
* `Sleep_health_and_lifestyle_dataset.csv`: El conjunto de datos utilizado (debe estar en la raíz del proyecto).

## 🛠️ Requisitos e Instalación

Para ejecutar este proyecto localmente, asegúrate de tener Python instalado y sigue estos pasos:

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/tu-usuario/tu-repo.git](https://github.com/tu-usuario/tu-repo.git)
    cd tu-repo
    ```

2.  **Instalar las dependencias:**
    Se recomienda usar un entorno virtual. Las librerías necesarias son `streamlit`, `pandas` y `plotly`.
    
    ```bash
    pip install streamlit pandas plotly
    ```

3.  **Preparar los datos:**
    Asegúrate de que el archivo `Sleep_health_and_lifestyle_dataset.csv` se encuentre en la misma carpeta que el script `lifestyle.py`.

## ▶️ Ejecución

Para iniciar la aplicación, ejecuta el siguiente comando en tu terminal:

```bash
streamlit run lifestyle.py