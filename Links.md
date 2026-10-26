A variety of links to different application examples of ADDA and to related codes.

<!-- toc -->

- [Codes that use ADDA](#codes-that-use-adda)
- [Tools that operate with ADDA input/output](#tools-that-operate-with-adda-inputoutput)
- [Branches/forks of ADDA](#branchesforks-of-adda)
- [Other related (DDA) codes](#other-related-dda-codes)
- [University courses](#university-courses)
- [Media and consolidated reports](#media-and-consolidated-reports)

<!-- tocstop -->

# Codes that use ADDA

Here we do not list wrappers that are supplied in [examples/](../blob/master/examples/) folder.

* [HoloPy](https://github.com/manoharan-lab/holopy) can be used as a Python wrapper for ADDA ([tutorial](https://holopy.readthedocs.io/en/latest/tutorial/dda_tutorial.html)).
* [R wrapper for ADDA](https://github.com/baptiste/adda/wiki/wrapper_primer).
* [plasmon_adda](https://github.com/aquilesC/plasmon_adda) - Python wrapper to calculate spectra of nanoparticles ([tutorial](https://github.com/aquilesC/plasmon_adda/blob/main/docs/tutorial.md)).
* [Python tool](https://github.com/yasokada/pySpherepts_171126) to generate spherical-quadrature points and wrappers/code snippets ([1](https://qiita.com/7of9/items/62151891b11b53857b46), [2](https://qiita.com/7of9/items/5c52189aba265d4c9d09)) to use them for orientation averaging with ADDA.
* [Graphical user interface](https://github.com/adda-team/adda-gui) based on Java.
* [Tutorial](https://github.com/rskschrom/dda_tutorial) for applying ADDA to complex ice crystals.
* [addatmatrix](https://gitlab.com/k.czajkowski/addatmatrix/) – Python code to run ADDA with multiple incident fields and calculate the T-matrix. Can also automatically install ADDA as a dependency.
* [C99 code](https://github.com/Kifye/Polarization) to calculates polarization of light scattered by dust particles in magnetic field using ADDA.
* [Python code](https://github.com/Danil169/Applying-ADDA-to-NFRHT) to calculate near-field radiative heat transfer between two particles using ADDA (proof of principle).
* [pyADDA-spectrum](https://github.com/JKoenig-spec/pyADDA-spectrum) - Python wrapper to calculate the spectra of granulated particles.
* [patch of ADDA](https://github.com/hazraatrayee/Beyond-Shell-Growth-Temporal-Evolution-of-the-Au-Ag-core-shell) to simulate spectra of Au@Ag core@shell nanoparticles.

# Tools that operate with ADDA input/output

Here we do not list tools/workflows that are supplied in [misc/](../blob/master/misc/) folder.

* Processing shape files:
  * [LiteBil](http://users.abo.fi/jkniivil/litebil/) allows visualization of ADDA and DDSCAT shape files (only on Windows).
  * Python scripts to visualize particle shape, colored by x-position, [using Matplotlib](https://qiita.com/7of9/items/0ae5d739dd7276f3e1ca) or [using Povray](https://qiita.com/7of9/items/383dd7ffc630b31db082) (the latter is much faster).
  * `adda_geom_info` from [ADDA geometry tools](https://bitbucket.org/planetarysystemresearch/adda-geometry-tools) provides basic information about the shape (e.g., ranges along all axes and mean position).
  * `embed_and_join` from [ADDA geometry tools](https://bitbucket.org/planetarysystemresearch/adda-geometry-tools) joins several shapes or puts one into a rectangular box.
  * `addaview` and `adda_shadow` from [SnowflakeToolkit](https://github.com/milasudril/snowflake-toolkit) provides 3D visualization or a single oriented image of a shape.
* Producing shape files:
  * [crystal_dda](https://github.com/rskschrom/crystal_dda) – Python script generating shape files of 2D planar branched ice crystals.
  * [SnowflakeToolkit](https://github.com/milasudril/snowflake-toolkit) – C++ package for generating ice and snow particles (including aggregates, riming, and melting).
  * `MeshConvert` from [ADDA geometry tools](https://bitbucket.org/planetarysystemresearch/adda-geometry-tools) converts `.obj` files to shape ones. Similar to [misc/pip](../blob/master/misc/pip/).
  * `SphereConvert` from [ADDA geometry tools](https://bitbucket.org/planetarysystemresearch/adda-geometry-tools) generates shape files for a set of spheres (based on text file listing sphere coordinates and radii).
* Producing shape files for DDSCAT that can also be read by ADDA:
  * [DDSCAT File Conversion Tool](http://nanohub.org/resources/ddaconvert) converts `.obj` files to shape ones. Similar to [misc/pip](../blob/master/misc/pip/).
  * [DDA polyhedral targets](http://www.fisica.unam.mx/cecilia/codes.html) – a collection of codes to generate shape files of polyhedra.
  * [DDSCAT-tools](https://github.com/feranick/ddscat-tools) generate a sphere randomly covered by smaller spheres, and a slab with a sphere on top of it.
  * [ScatPy](https://github.com/hohlraum/ScatPy) and its successor [pyddscat](https://github.com/benvial/pyddscat) generate and visualize complex shapes (among others).
  * [DDSCAT-inputgen](https://github.com/JustinEMoore/ddscat-inputgen) generates roughened spheres and spheroids.
  * [CrystalCreatorGUI](https://github.com/ChristinaBoukouvala/CrystalCreatorGUI) – a GUI for generating shape files of nanoparticles, based on Wulff constructions.
  * [EMBS](https://doi.org/10.6084/m9.figshare.13606304) - Python plugin for Blender to generate shape models of black carbon particles, potentially with coating.
  * [TEM2DDSCAT](https://github.com/DanielGueckelhorn/TEM2DDSCAT) generates 3D shape files from 2D TEM images by extrapolation. 
* Producing incident-beam files for ADDA:
  * Python scripts to produce paraxial versions of Hermite-Gaussian, Laguerre-Gaussian, Bessel, and Airy beams are given in ([Hui et al. 2022](https://doi.org/10.1364/JOSAA.458093)).
* Processing scattered fields:
  * [Python codes](https://github.com/a-virkki/ADDA-grid-plot-codes) to make spherical and standard plots of scattering-matrix elements computed over the whole sphere of scattering directions. 
* Processing internal fields:
  * `coherent_incoherent` from [ADDA geometry tools](https://bitbucket.org/planetarysystemresearch/adda-geometry-tools) calculates average and difference from average for internal fields from several ADDA runs.
  * [T-DDA](http://faculty.washington.edu/masiello/codes/t-dda/) – a code to compute the steady-state temperature distribution for a set of nanoparticles in a host medium. It starts from distributed absorption (heat) rates that can be computed by any standard DDA code, including ADDA. Those absorption rates are related to internal fields, but the specific input file format is not specified.

# Branches/forks/ports of ADDA

The following are works in progress with varying degree of completeness. Use them at your own risk and refer to corresponding developers for further information. Due to the nature of project-driven scientific software, some of them stay dormant for years, but we still hope to merge them into the `master` repository someday.

* Bessel beams implementation – already in the `master` branch, [#209](../issues/209).
* Simulations of electron-energy-loss spectroscopy (EELS) – [fork](https://github.com/alkichigin/adda), [#155](../issues/155).
* Improved (potentially) FCD formulation – [branch ifcd](../tree/ifcd).
* OpenCL acceleration for the Sparse mode – [branch sparse_ocl](../tree/sparse_ocl).
* Weighted discretization – [fork](https://github.com/bp190671/adda/tree/wd-21), [#12](../issues/12).
* NetCDF support and front-end – described in [report](https://www.archer.ac.uk/community/eCSE/eCSE07-12/eCSE_Final_Report.pdf), partly reflected at the [fork](https://github.com/cirrusUH/adda).
* Optimized calculation of Sommerfeld integrals (makes it negligibly fast for most problems) – [fork](https://github.com/anna-ae/adda), [#176](../issues/176).
* Support for complex refractive index of host (outer) medium and/or complex frequency – [fork](https://github.com/Sunmosk/adda-complex_freq), [#91](../issues/91), [#219](../issues/219).
* Efficient simulations for many refractive indices at once – [fork](https://github.com/Argencle/adda/tree/feature/shifted-cg-v2), [#121](../issues/121).
* Efficient simulations for many incident fields/orientations at once – [fork](https://github.com/inzhevatkin/adda/tree/Bicg_block), [#54](../issues/54).
* Multi-layered substrate (currently, two-layered in image approximation) - [fork](https://github.com/palatni/adda/tree/multi-surface), [#312](../issues/312), [#235](../issues/235).
* Bessel beams through angular-spectrum decomposition (compatible with the surface mode), [fork](https://github.com/stefaniagl/adda/tree/besselASD), [#339](../issues/339).
* Gaussian beams through angular-spectrum decomposition (compatible with the surface mode), [fork](https://github.com/stefaniagl/adda/tree/gaussianASD), [#339](../issues/339).
* CUDA support, including single-precision, optimized memory handling, and a few new iterative solvers, [port](https://github.com/michelgross34/adda-cuda).

# Other related (DDA) codes

This list is limited to the codes, which can simulate particle of finite sizes. Thus, it does not include many "coupled-dipoles" codes focusing on a set of small (nano-)particles, each being approximated by a single dipole (or a combination of electric and magnetic dipole). They can be found at other web sites mentioned at the end of this section.

* [DDSCAT](http://ddscat.wikidot.com/) – popular general-purpose DDA code.
* [DDscat.C++](http://space.univ.kiev.ua/Choliy/DDscatcpp/) – port of DDSCAT into C++.
* [nanoDDSCAT+](https://nanohub.org/resources/ddaplus) – GUI front end for DDSCAT.
* [OpenDDA](https://github.com/drjmcdonald/OpenDDA/) – highly-optimized DDA code, uses both MPI and OpenMP parallelization.
* [IFDDA](https://gitlab.com/ifdda/if-dda) – idiot-friendly DDA, a Fortran code (uses FFT and OpenMP) with GUI front end.
* [IFDDAM](https://gitlab.com/ifdda/if-ddam) – same as IF-DDA, but for multilayered host medium (and only 2D FFT is used).
* [DDA-GPU](https://github.com/steffen-kiess/dda) – GPU-accelerated (using OpenCL) DDA code. Algorithms are partly based on ADDA.
* [DDA-SI](https://scattport.org/index.php/light-scattering-software/volume-integral/list/448-dda-si-home-page) – Matlab DDA code which includes surface interaction (by Sommerfeld integrals), but lacks FFT acceleration.
* [pyDDA](https://github.com/kitchenknif/PyDDA) – port of DDA-SI into Python.
* [MPDDA](https://github.com/MasoudShabani/MPDDA-1.0) – basic DDA implementation on Matlab, which uses FFT and GPU.
* [_e_-DDA](http://faculty.washington.edu/masiello/codes/e-dda/) – DDA with electron excitation, simulates electron-energy loss spectroscopy (EELS) and cathodoluminescence (CL). Built upon DDSCAT 7.1. There is also an [outdated fork](https://github.com/gravitationalwave01/eDDA), built upon DDSCAT 7.3.
* [DDEELS](https://perso.unamur.be/~lhenrard/ddeels/ddeels.php) – similar to the above (simulates EELS and CL), but independent of other codes. Lacks FFT acceleration, but can account for substrate through image approximation.
* [VoxScatter](https://github.com/samuelpgroth/VoxScatter) – Matlab volume-integral-equation code. Can operate as standard DDA or as Method of Moments with evaluation of the double integrals of the Green's tensors. Employs 2D circulant preconditioning.
* [MARIE](https://github.com/thanospol/MARIE) – Matlab volume-integral-equation code, specialized for magnetic resonance imaging. Contains GUI.
* [pyGDM](https://pypi.org/project/pyGDM2), [torchGDM](https://pypi.org/project/torchgdm/) – Python/Fortran and Python/Torch (GPU accelerated) implementation of Green's dyadic method (equivalent to DDA), uses matrix inversion instead of FFT and iterative solvers.
* [PyDScat-GPU](https://github.com/croningp/NanoDiscovery/tree/main/Theory/PyDScat-GPU), [RD-DDA](https://github.com/croningp/RD-DDA) – Python implementation of DDA, based on matrix inversion, and its extension to accelerate multiple simulations (for shapes different by only a single dipole) using rank-one decomposition.
* [Topo-DDA](https://github.com/Raznov/Topo-DDA-forWin64) – Topological optimization using DDA
* [SGP-DDA](https://gitlab.com/MOGLI_BM/sgp-dda) – Multi-material optimization of particle composition based on DDA and sequential global programming
* [block-DDA](https://github.com/nmoteki/block-DDA) – C++ DDA code, including block-iterative solution for multiple incident fields
* [CoupledElectricMagneticDipoles.jl](https://github.com/augustinmuster/CoupledElectricMagneticDipoles.jl) – Julia implementation of DDA and CEMD, based on matrix inversion
* [CPDDA](https://gitlab.com/dmcxu1/cpdda) - Python implementation of DDA, including GPU acceleration (with CuPy)
* [CORAL](https://github.com/mglodge/CORAL) - C implementation of DDA (and other methods), including FCD polarizability and orientation averaging.
* [preconDDA](https://github.com/Toastlovesjam/preconDDA) - Python implementation of DDA, running on GPU (with CuPy and PyTorch) and including 3D circulant preconditioning.

See also

* [List of DDA codes at Wikipedia](http://en.wikipedia.org/wiki/Discrete_dipole_approximation_codes).
* [Volume-integral section at Scattport](http://www.scattport.org/index.php/light-scattering-software/volume-integral).

# University courses

* [Computational light scattering](https://wiki.helsinki.fi/xwiki/bin/view/PAP315/), University of Helsinki.
* [Astrophysical light scattering problems](https://wiki.helsinki.fi/xwiki/bin/view/PAP316/), University of Helsinki.
* [Small bodies in the Solar system I, comets](https://wiki.helsinki.fi/xwiki/bin/view/PSR/Planetary%20System%20Research%20group/Courses/Comets/), University of Helsinki (2008–2013).
* [Atmospheric Radiative Transfer](https://eas.gatech.edu/courses/eas8803-5) ([lecture 18](http://web.archive.org/web/20170829155035/http://irina.eas.gatech.edu/EAS8803_SPRING2012/Lec18.pdf)), Georgia Institute of Technology.

# Media and consolidated reports

* [History of Russian market of open-source software](http://www.opennet.ru/docs/RUS/fss_history2/) (in Russian, May 2010)
* McFarquhar G.M. and Um J. Influences of orientation averaging scheme on the scattering properties of atmospheric ice crystals: Applications to atmospheric halo formation, [_2014 Blue Waters Annual Report_](https://bluewaters.ncsa.illinois.edu/liferay-content/document-library/BW_2014_AR.pdf), pp. 48–49.
* Um J. and McFarquhar G.M. Applicability of geometric optics method for calculations of single scattering properties of atmospheric ice crystals, [_2015 Blue Waters Annual Report_](https://bluewaters.ncsa.illinois.edu/liferay-content/document-library/BW%20Annual%20Report%202015/BW_AR_15.pdf), [pp. 56–57](https://bluewaters.ncsa.illinois.edu/liferay-content/document-library/BW%20Annual%20Report%202015/ST%20PDFs/BWbook2015_Um.pdf).
* [Biophysicist from NSU developed a code for optical studies of interstellar dust, nanoparticles and blood cells](https://www.nsu.ru/n/media/news/news-old-site/biofizik-ngu-razrabotal-kompyuternuyu-programmu-dlya-opticheskikh-issledovaniy-mezhzvyezdnoy-pyli-na/) (in Russian, May 2016)
* [Computer code of Siberian scientists can detect the "decease signal"](http://www.nsktv.ru/news/technology/kompyuternaya_programma_novosibirskikh_uchenykh_pomozhet_raspoznat_signal_bolezni_270520161734/) (Video in Russian, May 2016)
* Um J. and McFarquhar G.M. Dependence of the directional intensity and polarization of light scattered by small ice crystals on their shape and size: Applications for airborne cloud probes, [_2016 Blue Waters Annual Report_](https://bluewaters.ncsa.illinois.edu/portal_data_src/BW_AR_16_linked.pdf), [pp. 76–78](https://bluewaters.ncsa.illinois.edu/liferay-content/document-library/BW%20Annual%20Report%202016/bwar16_um.pdf).
* Um J. and McFarquhar G.M. Impacts of orientation and morphology of small atmospheric ice crystals on in-situ aircraft measurements: Scattering calculations, [_2017 Blue Waters Annual Report_](https://bluewaters.ncsa.illinois.edu/liferay-content/document-library/BW_AR_2017.pdf), [pp. 92–93](https://bluewaters.ncsa.illinois.edu/liferay-content/document-library/BW%20Annual%20Report%202017/bwar17_um.pdf).

