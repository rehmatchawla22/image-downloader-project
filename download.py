from icrawler.builtin import BingImageCrawler
import os

def download_images(query, num_images):
    """
    Downloads images from Bing for the given query using icrawler.
    """
    output_dir = os.path.join("images", query)
    os.makedirs(output_dir, exist_ok=True)  # create folder if it doesn't exist

    crawler = BingImageCrawler(storage={'root_dir': output_dir})
    crawler.crawl(keyword=query, max_num=num_images)

    return output_dir  # return folder path