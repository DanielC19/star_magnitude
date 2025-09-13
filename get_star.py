from astroquery.skyview import SkyView
from astropy import units as u
import numpy as np

def get_star_image_skyview(star_name, survey='DSS2 Red', radius_arcmins=120):
    try:
        # Get image from SkyView
        skyview_images = SkyView.get_images(
            position=star_name,
            survey=survey,
            radius=radius_arcmins*u.arcmin,
            pixels=512,
            deedger="skyview.process.Deedger",
            scaling='Linear',
        )
        print(f"SkyView returned {len(skyview_images)} images")

        if skyview_images and len(skyview_images) > 0:

            image_data = skyview_images[0][0].data

            print(f"Image successfully retrieved!")

            # Handle NaN values if present
            if np.any(np.isnan(image_data)):
                print("Warning: Image contains NaN values, replacing with median")
                median_val = np.nanmedian(image_data)
                image_data = np.nan_to_num(image_data, nan=median_val)

            # Normalize the image data for display
            normalized_data = image_data.copy()
            normalized_data = normalized_data - np.min(normalized_data)
            if np.max(normalized_data) > 0:
                normalized_data = (normalized_data / np.max(normalized_data) * 255).astype(np.uint8)

            return normalized_data

        else:
            print(f"No images found in {survey} survey for {star_name}")
            return None

    except Exception as e:
        print(f"SkyView query failed: {e}")
        return None


def get_star_images(stars):
    results = {}

    for star_name in stars:
        print(f"\n{'='*50}")
        print(f"Processing {star_name}")
        print(f"{'='*50}")

        result = get_star_image_skyview(star_name, survey='DSS2 Red', radius_arcmins=stars[star_name])

        if result is not None:
            normalized_data = result
            results[star_name] = normalized_data
            print(f"Successfully processed {star_name}")
        else:
            print(f"Failed to get image for {star_name}")

    return results
