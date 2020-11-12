[clBLAS library](https://github.com/clMathLibraries/clBLAS) provides the optimized way to perform linear-algebra operations in OpenCL version of ADDA. Currently we are only testing its virtues, but it may become linked by default in the future. The following guidelines are based on clBLAS version 2.12.0.

<!-- toc -->

- [Unix](#unix)
- [macOS](#macos)
- [Windows](#windows)

<!-- tocstop -->

# Unix

* Either obtain a special package, e.g. [libclblas-dev](http://packages.ubuntu.com/search?keywords=libclblas-dev) for Ubuntu.
* Or download it from the [official repository](https://github.com/clMathLibraries/clBLAS/releases). Then you will also need to update the environment:
  * either add `include` subdirectory of the install directory to environmental variable `C_INCLUDE_PATH` and `lib64` - to `LIBRARY_PATH` and `LD_LIBRARY_PATH` (for linking and runtime). Setting `LD_LIBRARY_PATH` can be replaced by modifying `/etc/ld.so.conf`.
  * or specify paths to `../include` and `../lib64` subdirectories of the install directory in file `src/ocl/Makefile`, as described in [CompilingADDA](CompilingADDA). Also update `LD_LIBRARY_PATH` as described above.

# macOS

* Get [the package from Homebrew](https://formulae.brew.sh/formula/clblas) or other package manager.
* Otherwise, follow the [Unix instructions](#unix).

# Windows

If you just want to use [ADDA executables for Windows](PackageDescription#windows-executables), do not worry about clBLAS at all. An appropriate DLL is included in the corresponding package.

If you want to compile `adda_ocl` on Windows yourself, proceed further:

* Download and unzip the [latest release](https://github.com/clMathLibraries/clBLAS/releases) for Windows.
* If you are setting up the MinGW/MSYS environment with [advanced instructions](InstallingMinGW#advanced-options) follow those instructions.  
* Alternatively, do the following:
  * specify paths to `include` and `bin` subdirectories of the install directory in file `src/ocl/Makefile`, as described in [CompilingADDA](CompilingADDA). 
  * To avoid need to move DLLs together with ADDA executables add `bin` subdirectory to environmental variable `PATH`