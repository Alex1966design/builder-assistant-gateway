from logging.config import dictConfig


def setup_logging(level: str = "INFO") -> None:
	"""Configure simple console logging for the application."""
	dictConfig(
		{
			"version": 1,
			"handlers": {
				"console": {
					"class": "logging.StreamHandler",
					"formatter": "default",
				}
			},
			"formatters": {
				"default": {
					"format": "%(asctime)s %(levelname)s %(name)s - %(message)s",
				}
			},
			"root": {"handlers": ["console"], "level": level},
		}
	)

from logging.config import dictConfig

def setup_logging(level: str = "INFO") -> None:
    dictConfig({
        "version": 1,
        "formatters": {"default": {"format": "%(asctime)s %(levelname)s %(name)s - %(message)s"}},
        "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "default"}},
        "root": {"handlers": ["console"], "level": level},
    })
