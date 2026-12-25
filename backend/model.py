from ultralytics import YOLO
from ultralytics.engine.results import Results
from loguru import logger
from pathlib import Path

import cv2

BASE_DIR = Path(__file__).resolve().parent.parent
WEIGHTS_PATH = BASE_DIR / "weights" / "best.pt"


def load_model(weights_path: str | Path = WEIGHTS_PATH) -> YOLO | None:
    """
    Loads YOLO model from the given weights path.
    Returns the loaded model or None if loading failed.
    """
    try:
        model = YOLO(str(weights_path))
        logger.info(f"YOLO uploaded successfully {weights_path}")
        device = next(model.model.parameters()).device
        logger.debug(f"Model device: {device}")
        return model

    except Exception:
        logger.exception("FAILED to load YOLO model")
        return None


def predict_image(model: YOLO, image: str | Path) -> list[Results] | None:
    """
    Runs prediction on the input image.
    Returns prediction results or None if prediction failed.
    """
    try:
        logger.info(f"Start prediction")
        result = model.predict(
            image,
            conf=0.4,  # порог уверенности модели
        )
        logger.info(f"Prediction successfully")
        return result

    except Exception:
        logger.exception("FAILED to prediction")
    return None


# if __name__ == "__main__":
#     path_to_image = input("Путь к картинке: ")
#     model = load_model()
#     predictions = predict_image(model, path_to_image)
#     print("Predictions complete!")
#     result = predictions[0]
#     annotated_image = result.plot()
#     cv2.imshow('Result', annotated_image)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
