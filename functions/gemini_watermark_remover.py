import subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import os
import time
from tqdm import tqdm
import threading

def remove_gemini_images_watermark():
    start = time.time()

    done = [False]
    
    def run_process():
        subprocess.run(
            "pnpm dlx @pilio/gemini-watermark-remover remove data/generated --out-dir data/output --overwrite",
            shell=True,
            check=True
        )
        done[0] = True

    thread = threading.Thread(target=run_process)
    thread.start()

    with tqdm(desc="Removing watermarks", unit="img", dynamic_ncols=True) as pbar:
        last_images = 0
        SECONDS_PER_IMAGE = 4
        while not done[0]:
            time.sleep(0.5)
            elapsed = time.time() - start
            estimated_images = int(elapsed / SECONDS_PER_IMAGE)
            pbar.update(max(0, estimated_images - last_images))
            last_images = estimated_images
            ips = 1 / SECONDS_PER_IMAGE
            pbar.set_postfix({
                "img/s": f"{ips:.2f}",
                "elapsed": f"{elapsed:.0f}s"
            })
        total_time = time.time() - start
        pbar.set_postfix({
            "img/s": f"{1/SECONDS_PER_IMAGE:.2f}",
            "done": f"{int(total_time/SECONDS_PER_IMAGE)} imgs"
        })

    print(f"\nTime taken: {time.time() - start:.2f} seconds")

    # with tqdm(desc="Processing Images", unit="run", dynamic_ncols=True, bar_format="{desc}: {elapsed}") as pbar:
    #     while not done[0]:
    #         time.sleep(1)
    #         pbar.refresh()

    # end = time.time()

    # print(f"\nTime taken: {end - start:.2f} seconds")


    if False:
        INPUT_DIR = Path("data/generated")
        OUTPUT_DIR = Path("data/output")

        EXTS = {".png", ".jpg", ".jpeg", ".webp"}

        MAX_WORKERS = min(8, os.cpu_count() or 4) 
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        images = [
            p for p in INPUT_DIR.iterdir()
            if p.suffix.lower() in EXTS
        ]

        print(f"Found {len(images)} images")
        print(f"Using {MAX_WORKERS} parallel workers")

        def process_image(img_path: Path):
            out_file = OUTPUT_DIR / img_path.name

            subprocess.run([
                "pnpm",
                "dlx",
                "@pilio/gemini-watermark-remover",
                "remove",
                str(img_path),
                "--out-dir",
                str(OUTPUT_DIR),
                "--overwrite"
            ], check=True)

            return img_path.name

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = [executor.submit(process_image, img) for img in images]

            for future in as_completed(futures):
                try:
                    name = future.result()
                    print(f"✔ Processed: {name}")
                except Exception as e:
                    print(f"❌ Failed: {e}")


# import subprocess
# from pathlib import Path

# def remove_gemini_images_watermark(input_folder="data/generated", output_folder="data/output"):
#     input_path = Path(input_folder)
#     output_path = Path(output_folder)
#     output_path.mkdir(parents=True, exist_ok=True)

#     exts = {".png", ".jpg", ".jpeg", ".webp"}

#     for img in input_path.iterdir():
#         if img.suffix.lower() in exts:
#             out_file = output_path / img.name

#             subprocess.run(
#                 f'pnpm dlx @pilio/gemini-watermark-remover remove "{img}" --output "{out_file}"',
#                 shell=True,
#                 check=True
#             )

#             print(f"Processed: {img.name}")