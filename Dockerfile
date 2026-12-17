# base image
FROM python:3.14.6

# working directory
WORKDIR /app

# copy all the files to workdir
COPY . /app

# Run necessary commands 
RUN pip install -r requirements.txt

# Environment variables

# Port mapping
EXPOSE 8501

# Final Command
CMD ["streamlit", "run", "/app/ui.py"]