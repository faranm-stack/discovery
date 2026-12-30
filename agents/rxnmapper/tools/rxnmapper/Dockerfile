FROM continuumio/miniconda3:latest

WORKDIR /app

RUN apt-get update && apt-get install -y build-essential curl ca-certificates wget git \
    && rm -rf /var/lib/apt/lists/*

RUN conda create -n tool python=3.11 -y && conda clean -afy

ENV PATH="/opt/conda/envs/tool/bin:$PATH"
ENV CONDA_DEFAULT_ENV=tool
ENV LD_LIBRARY_PATH="/opt/conda/envs/tool/lib:$LD_LIBRARY_PATH"

RUN pip install --no-cache-dir 'setuptools<81' rxnmapper rdkit

# torch>=2.6 loads with weights_only=True, which rejects the legacy-format checkpoint
# bundled inside the rxnmapper package. Re-save that packaged file once, at build time.
RUN python -c "import glob, os, rxnmapper, torch; d = os.path.dirname(rxnmapper.__file__); [torch.save(torch.load(p, map_location='cpu', weights_only=False), p) for p in glob.glob(os.path.join(d, 'models', '**', 'pytorch_model.bin'), recursive=True)]"

COPY app/ /app/
RUN chmod +x /app/entrypoint.py
RUN mkdir -p /input /output

ENV TOOL_INPUT_DIR=/input
ENV TOOL_OUTPUT_DIR=/output
ENV PYTHONPATH=/app:$PYTHONPATH

CMD ["/bin/bash"]
