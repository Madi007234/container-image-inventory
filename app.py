from container_image_inventory.engine import analyze
from container_image_inventory.reporting import main

if __name__ == "__main__":
    raise SystemExit(main('Container Image Inventory', analyze))
