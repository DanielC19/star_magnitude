import matplotlib.pyplot as plt
from get_star import get_star_images

if __name__ == "__main__":
    # Acá pueden agregar más estrellas
    # La key con los números son los arcominutos que abarca la región
    # La pueden determinar por tanteo viendo como sale la imagen
    # También lo pueden usar para hacer "zoom"
    stars = {
        'Omicron Persei': 6,
        'Vega': 12,
    }
    # Obtener las imágenes de las estrellas
    # Formato del resultado: { 'nombre_estrella': imagen_normalizada }
    star_images = get_star_images(stars)

    # Mostrar las imágenes normalizadas para que tengan de referencia
    for star_name, normalized_data in star_images.items():
        plt.figure(figsize=(12, 10))
        plt.imshow(normalized_data, cmap='gray', origin='lower')
        plt.colorbar(label='Intensidad normalizada (0-255)')
        plt.title(f'{star_name}')
        plt.xlabel('X pixels')
        plt.ylabel('Y pixels')
        plt.show()