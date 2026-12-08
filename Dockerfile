# small python image, same version as my laptop
FROM python:3.12-slim

WORKDIR /app

# only what the tests need, the webcam part can't run in docker on windows anyway
RUN pip install --no-cache-dir google-genai pytest

# copy my code into the image
COPY *.py ./

# running the container = running my tests
CMD ["pytest", "test_glassbox.py", "-v"]