FROM ubuntu:22.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates git gfortran gcc g++ make perl m4 csh libnetcdf-dev libnetcdff-dev libpng-dev zlib1g-dev python3 file && rm -rf /var/lib/apt/lists/*
ARG ENGINE_COMMIT=9801186f3ef8a500ec106aecfdcb051c4d1e38db
RUN git clone --filter=blob:none --no-checkout https://github.com/openwfm/WRF-SFIRE.git /engine && cd /engine && git fetch --depth 1 origin "$ENGINE_COMMIT" && git checkout --detach "$ENGINE_COMMIT" && git submodule update --init --depth 1 phys/noahmp
WORKDIR /engine
ENV NETCDF=/usr NETCDFF=/usr WRF_EM_CORE=1 WRF_NMM_CORE=0 NETCDF_classic=1
RUN printf '1\n0\n' | ./configure > configure.log 2>&1; cat configure.log; test -f configure.wrf
RUN sed -i 's/-fbacktrace/-fbacktrace -fallow-argument-mismatch/g' configure.wrf && sed -i 's/-lwrfio_nf -L\/usr\/lib/-lwrfio_nf -L\/usr\/lib -lnetcdff -lnetcdf/' configure.wrf && ./compile -j 2 em_fire > compile.log 2>&1 || { tail -n 60 compile.log; exit 1; }; test -x main/ideal.exe && test -x main/wrf.exe || { tail -n 80 compile.log; exit 1; }
CMD ["/bin/bash"]
