from spack.package import *

class Adda(Package):
    """ADDA: Light scattering simulations."""
    homepage = "https://github.com/adda-team/adda"
    url = "https://github.com/adda-team/adda/archive/refs/heads/master.zip"
    git = "https://github.com/adda-team/adda.git"

    version('v1.4.0', branch="master")

    variant("mpi", default=False, description="Build with MPI support")
    variant("ocl", default=False, description="Build with OpenCL support")

    depends_on("fftw-mpi")
    depends_on("openmpi", when="+mpi")
    depends_on("ocl-icd", when="+ocl")
    depends_on("clfft", when="+ocl")

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        if "+mpi" in spec:
            make("-C", "src", "mpi")
            install("src/mpi/adda_mpi", prefix.bin)
        elif "+ocl" in spec:
            make("-C", "src", "ocl")
            install("src/ocl/adda_ocl", prefix.bin)
        else:
            make("-C", "src", "seq")
            install("src/seq/adda", prefix.bin)

