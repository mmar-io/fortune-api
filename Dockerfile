FROM rockylinux:10-minimal

RUN microdnf install -y python3.14 python3.14-pip && microdnf clean all
WORKDIR /app
COPY . .
RUN pip3.14 install --no-cache-dir .
ENV UVICORN_HOST="0.0.0.0"
ENV UVICORN_PORT="9000"
EXPOSE 9000
CMD ["uvicorn", "fortune.__main__:app"]
