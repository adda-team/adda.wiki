Development of ADDA is mostly performed in the framework of scientific projects. In the following, a list of publications, relevant to different parts of ADDA, is presented. Although the manual provides a brief description of all ADDA functionality, we recommend citing the original papers listed below (containing more details) when you use the corresponding functions of ADDA. Please cite the manual only for those parts which are not published elsewhere.

<!-- toc -->

- [General description](#general-description)
- [Specific aspects](#specific-aspects)
  * [OpenCL (GPU-accelerated) version](#opencl-gpu-accelerated-version)
  * [Sparse (non-FFT) mode](#sparse-non-fft-mode)
  * [Different implemented DDA formulations](#different-implemented-dda-formulations)
    + [Filtered coupled dipoles (FCD)](#filtered-coupled-dipoles-fcd)
    + [Integration of Green's tensor (IGT)](#integration-of-greens-tensor-igt)
    + [Lattice-dispersion relation (LDR)](#lattice-dispersion-relation-ldr)
  * [Particles much larger than the wavelength](#particles-much-larger-than-the-wavelength)
  * [Metallic nanoparticles](#metallic-nanoparticles)
  * [Surface mode](#surface-mode)
  * [Rectangular dipoles (cuboid voxels)](#rectangular-dipoles-cuboid-voxels)
  * [WKB approximation as initial guess](#wkb-approximation-as-initial-guess)
  * [Shapes](#shapes)
    + [Axisymmetric](#axisymmetric)
    + [Bisphere](#bisphere)
    + [Capsule](#capsule)
    + [Chebyshev particle](#chebyshev-particle)
    + [Coated spheres](#coated-spheres)
    + [Cylinder](#cylinder)
    + [Cube (box)](#cube-box)
    + [Egg](#egg)
    + [Ellipsoid](#ellipsoid)
    + [Red blood cell (RBC)](#red-blood-cell-rbc)
    + [Granule generator](#granule-generator)
  * [Incident fields](#incident-fields)
    + [Bessel beam](#bessel-beam)
  * [Calculated quantities](#calculated-quantities)
    + [Radiation forces](#radiation-forces)
    + [Internal fields](#internal-fields)
    + [Near fields](#near-fields)
    + [Mueller matrix integrated over the azimuthal angle](#mueller-matrix-integrated-over-the-azimuthal-angle)
    + [Decay rate (emission) enhancement](#decay-rate-emission-enhancement)
    + [EELS and cathodoluminescence](#EELS-and-cathodoluminescence)
  * [Comparisons](#comparisons)
    + [with other DDA codes](#with-other-dda-codes)
    + [with other light-scattering methods](#with-other-light-scattering-methods)
- [Additional packages](#additional-packages)
  * [hyperfun](#hyperfun)
  * [near\_field](#near_field)
  * [pip](#pip)
- [General DDA theory](#general-dda-theory)
  * [Review of the DDA theory](#review-of-the-dda-theory)
  * [Underlying volume-integral equation](#underlying-volume-integral-equation)
  * [Convergence of DDA](#convergence-of-dda)
  * [Extrapolation technique](#extrapolation-technique)
  * [Symmetry tests for the DDA results](#symmetry-tests-for-the-dda-results)
  * [Review of a point dipole](#review-of-a-point-dipole)

<!-- tocstop -->

# General description

Yurkin M.A. and Hoekstra A.G. The discrete-dipole-approximation code ADDA: capabilities and known limitations, [_J. Quant. Spectrosc. Radiat. Transfer_ **112**, 2234–2247](http://doi.org/10.1016/j.jqsrt.2011.01.031) (2011).

# Specific aspects

## OpenCL (GPU-accelerated) version

* Huntemann M., Heygster G., and Hong G. Discrete dipole approximation simulations on GPUs using OpenCL – Application on cloud ice particles, [_J. Comput. Sci._ **2**, 262–271](http://doi.org/10.1016/j.jocs.2011.05.011) (2011).
* Argentin C., Chaumet P.C., Gross M., and Yurkin M.A. Floating-point–consistent cross-verification framework for reproducible and interoperable DDA solvers with fair benchmarking, [_Comput. Phys. Commun._ **325**, 110172](http://doi.org/10.1016/j.cpc.2026.110172) (2026).

## Sparse (non-FFT) mode

Leinonen J., Moisseev D., and Nousiainen T. Linking snowflake microstructure to multi-frequency radar observations, [_J. Geophys. Res.: Atmos._ **118**, 3259–3270](http://doi.org/10.1002/jgrd.50163) (2013).

## Different implemented DDA formulations

### Filtered coupled dipoles (FCD)

* Piller N.B. and Martin O.J.F. Increasing the performance of the coupled-dipole approximation: A spectral approach, [_IEEE Trans. Antennas Propag._ **46**, 1126–1137](http://doi.org/10.1109/8.718567) (1998).
* Yurkin M.A., Min M., and Hoekstra A.G. Application of the discrete dipole approximation to very large refractive indices: Filtered coupled dipoles revived, [_Phys. Rev. E_ **82**, 036703](http://doi.org/10.1103/PhysRevE.82.036703) (2010).

### Integration of Green's tensor (IGT)

* Chaumet P.C., Sentenac A., and Rahmani A. Coupled dipole method for scatterers with large permittivity, [_Phys. Rev. E_ **70**, 036606](http://doi.org/10.1103/PhysRevE.70.036606) (2004).
* Smunev D.A., Chaumet P.C., and Yurkin M.A. Rectangular dipoles in the discrete dipole approximation, [_J. Quant. Spectrosc. Radiat. Transfer_ **156**, 67–79](http://doi.org/10.1016/j.jqsrt.2015.01.019) (2015).

### Lattice-dispersion relation (LDR)

* Draine B.T. and Goodman J.J. Beyond Clausius–Mossotti: wave propagation on a polarizable point lattice and the discrete dipole approximation, [_Astrophys. J._ **405**, 685–697](http://doi.org/10.1086/172396) (1993).
* Argentin C., Chaumet P.C., Gross M., and Yurkin M.A. Floating-point–consistent cross-verification framework for reproducible and interoperable DDA solvers with fair benchmarking, [_Comput. Phys. Commun._ **325**, 110172](http://doi.org/10.1016/j.cpc.2026.110172) (2026).

## Particles much larger than the wavelength

Yurkin M.A., Maltsev V.P., and Hoekstra A.G. The discrete dipole approximation for simulation of light scattering by particles much larger than the wavelength, [_J. Quant. Spectrosc. Radiat. Transfer_ **106**, 546–557](http://doi.org/10.1016/j.jqsrt.2007.01.033) (2007).

## Metallic nanoparticles

* Yurkin M.A., de Kanter D., and Hoekstra A.G. Accuracy of the discrete dipole approximation for simulation of optical properties of gold nanoparticles, [_J. Nanophoton._ **4**, 041585](http://doi.org/10.1117/1.3335329) (2010).
* Makarenko A.O., Yurkin M.A., Shcherbakov A.A., and Lapine M. Electromagnetics of deeply subwavelength metamaterial particles, [_Phys. Rev. B_ **113**, 195153](http://doi.org/10.1103/5tkn-vst4) (2026).


## Surface mode

Yurkin M.A. and Huntemann M. Rigorous and fast discrete dipole approximation for particles near a plane interface, [_J. Phys. Chem. C_ **119**, 29088–29094](http://doi.org/10.1021/acs.jpcc.5b09271) (2015).

## Rectangular dipoles (cuboid voxels)

Smunev D.A., Chaumet P.C., and Yurkin M.A. Rectangular dipoles in the discrete dipole approximation, [_J. Quant. Spectrosc. Radiat. Transfer_ **156**, 67–79](http://doi.org/10.1016/j.jqsrt.2015.01.019) (2015).

## WKB approximation as initial guess

Inzhevatkin K.G. and Yurkin M.A. Uniform-over-size approximation of the internal fields for scatterers with low refractive-index contrast, [_J. Quant. Spectrosc. Radiat. Transfer_ **277**, 107965](http://doi.org/10.1016/j.jqsrt.2021.107965) (2022).

## Shapes

### Axisymmetric

Gilev K.V., Eremina E., Yurkin M.A., and Maltsev V.P. Comparison of the discrete dipole approximation and the discrete source method for simulation of light scattering by red blood cells, [_Opt. Express_ **18**, 5681–5690](http://doi.org/10.1364/OE.18.005681) (2010).

### Bisphere

Schmidt K., Yurkin M.A., and Kahnert M. A case study on the reciprocity in light scattering computations, [_Opt. Express_ **20**, 23253–23274](http://doi.org/10.1364/OE.20.023253) (2012).

### Capsule

Hahn D.V., Limsui D., Joseph R.I., Baldwin K.C., Boggs N.T., Carr A.K., Carter C.C., Han T.S., and Thomas M.E. Shape characteristics of biological spores, [_SPIE Proceedings_ **6954**, 69540W](http://doi.org/10.1117/12.777637).

### Chebyshev particle

Schmidt K., Yurkin M.A., and Kahnert M. A case study on the reciprocity in light scattering computations, [_Opt. Express_ **20**, 23253–23274](http://doi.org/10.1364/OE.20.023253) (2012).

### Coated spheres

Tyynelä J., Nousiainen T., Göke S., and Muinonen K. Modeling C-band single scattering properties of hydrometeors using discrete-dipole approximation and T-matrix method, [_J. Quant. Spectrosc. Radiat. Transfer_ **110**, 1654–1664](http://doi.org/10.1016/j.jqsrt.2009.02.020) (2009).

### Cylinder

* Schmidt K., Yurkin M.A., and Kahnert M. A case study on the reciprocity in light scattering computations, [_Opt. Express_ **20**, 23253–23274](http://doi.org/10.1364/OE.20.023253) (2012).
* Bi L., Yang P., and Kattawar G.W. Edge-effect contribution to the extinction of light by dielectric disks and cylindrical particles, [_Appl. Opt._ **49**, 4641–4646](http://doi.org/10.1364/AO.49.004641) (2010).

### Cube (box)

* Yurkin M.A. and Kahnert M. Light scattering by a cube: accuracy limits of the discrete dipole approximation and the T-matrix method, [_J. Quant. Spectrosc. Radiat. Transfer_ **123**, 176–183](http://doi.org/10.1016/j.jqsrt.2012.10.001) (2013).
* Makarenko A.O., Yurkin M.A., Shcherbakov A.A., and Lapine M. Electromagnetics of deeply subwavelength metamaterial particles, [_Phys. Rev. B_ **113**, 195153](http://doi.org/10.1103/5tkn-vst4) (2026).

### Egg

Hahn D.V., Limsui D., Joseph R.I., Baldwin K.C., Boggs N.T., Carr A.K., Carter C.C., Han T.S., and Thomas M.E. Shape characteristics of biological spores, [_SPIE Proceedings_ **6954**, 69540W](http://doi.org/10.1117/12.777637).

### Ellipsoid

Bi L., Yang P., Kattawar G.W., and Kahn R. Single-scattering properties of triaxial ellipsoidal particles for a size parameter range from the Rayleigh to geometric-optics regimes, [_Appl. Opt._ **48**, 114–126](http://doi.org/10.1364/AO.48.000114) (2009).

### Red blood cell (RBC)

Yurkin M.A. [_Discrete dipole simulations of light scattering by blood cells_](http://www.science.uva.nl/research/scs/papers/archive/Yurkin2007c.pdf), PhD thesis, University of Amsterdam (2007).

### Granule generator

Yurkin M.A., Semyanov K.A., Maltsev V.P., and Hoekstra A.G. Discrimination of granulocyte subtypes from light scattering: theoretical analysis using a granulated sphere model, [_Opt. Express_ **15**, 16561–16580](http://doi.org/10.1364/OE.15.016561) (2007).

## Incident fields

### Bessel beam

Glukhova S.A. and Yurkin M.A. Vector Bessel beams: General classification and scattering simulations, [_Phys. Rev. A_ **106**, 033508](https://doi.org/10.1103/PhysRevA.106.033508) (2022).

## Calculated quantities

### Radiation forces

Hoekstra A.G., Frijlink M., Waters L.B.F.M., and Sloot P.M.A. Radiation forces in the discrete-dipole approximation, [_J. Opt. Soc. Am. A_ **18**, 1944–1953](http://doi.org/10.1364/JOSAA.18.001944) (2001).

### Internal fields

Hoekstra A.G., Rahola J., and Sloot P.M.A. Accuracy of internal fields in volume integral equation simulations of light scattering, [_Appl. Opt._ **37**, 8482–8497](http://doi.org/10.1364/AO.37.008482) (1998).

### Near fields

If you use [near\_field](../blob/master/misc/near_field) package see [corresponding section](#near_field) below. Alternatively, the workaround with box filled with dummy dipoles is described in

Yurkin M.A. and Huntemann M. Rigorous and fast discrete dipole approximation for particles near a plane interface, [_J. Phys. Chem. C_ **119**, 29088–29094](http://doi.org/10.1021/acs.jpcc.5b09271) (2015).

### Mueller matrix integrated over the azimuthal angle

Yurkin M.A. Symmetry relations for the Mueller scattering matrix integrated over the azimuthal angle, [_J. Quant. Spectrosc. Radiat. Transfer_ **131**, 82–87](http://doi.org/10.1016/j.jqsrt.2012.11.023) (2013).

### Decay rate (emission) enhancement

* D’Agostino S., Della Sala F., and Andreani L.C. Dipole decay rates engineering via silver nanocones, [_Plasmonics_ **8**, 1079–1086](http://doi.org/10.1007/s11468-013-9512-3) (2013).
* Moskalensky A.E. and Yurkin M.A. Energy budget and optical theorem for scattering of source-induced fields, [_Phys. Rev. A_ **99**, 053824](http://doi.org/10.1103/PhysRevA.99.053824) (2019).

### EELS and cathodoluminescence

Kichigin A.A. and Yurkin M.A. Simulating electron energy-loss spectroscopy and cathodoluminescence for particles in arbitrary host medium using the discrete dipole approximation, [_J. Phys. Chem. C_ **127**, 4154–4167](https://doi.org/10.1021/acs.jpcc.2c06813) (2023).

## Comparisons

### with other DDA codes

* Penttila A., Zubko E., Lumme K., Muinonen K., Yurkin M.A., Draine B.T., Rahola J., Hoekstra A.G., and Shkuratov Y. Comparison between discrete dipole implementations and exact techniques, [_J. Quant. Spectrosc. Radiat. Transfer_ **106**, 417–436](http://doi.org/10.1016/j.jqsrt.2007.01.026) (2007).
* Argentin C., Chaumet P.C., Gross M., and Yurkin M.A. Floating-point–consistent cross-verification framework for reproducible and interoperable DDA solvers with fair benchmarking, [_Comput. Phys. Commun._ **325**, 110172](http://doi.org/10.1016/j.cpc.2026.110172) (2026).

### with other light-scattering methods

* Yurkin M.A., Hoekstra A.G., Brock R.S., and Lu J.Q. Systematic comparison of the discrete dipole approximation and the finite difference time domain method for large dielectric scatterers, [_Opt. Express_ **15**, 17902–17911](http://doi.org/10.1364/OE.15.017902) (2007).
* Gilev K.V., Eremina E., Yurkin M.A., and Maltsev V.P. Comparison of the discrete dipole approximation and the discrete source method for simulation of light scattering by red blood cells, [_Opt. Express_ **18**, 5681–5690](http://doi.org/10.1364/OE.18.005681) (2010).
* Liu C., Bi L., Panetta R.L., Yang P., and Yurkin M.A. Comparison between the pseudo-spectral time domain method and the discrete dipole approximation for light scattering simulations, [_Opt. Express_ **20**, 16763–16776](http://doi.org/10.1364/OE.20.016763) (2012).
* Yurkin M.A. and Kahnert M. Light scattering by a cube: accuracy limits of the discrete dipole approximation and the T-matrix method, [_J. Quant. Spectrosc. Radiat. Transfer_ **123**, 176–183](http://doi.org/10.1016/j.jqsrt.2012.10.001) (2013).
* Podowitz D.I., Liu C., Yang P., and Yurkin M.A. Comparison of the pseudo-spectral time domain method and the discrete dipole approximation for light scattering by ice spheres, [_J. Quant. Spectrosc. Radiat. Transfer_ **146**, 402–409](http://doi.org/10.1016/j.jqsrt.2014.02.032) (2014)
* Räbinä J., Mönkölä S., Rossi T., Penttilä A., and Muinonen K. Comparison of discrete exterior calculus and discrete-dipole approximation for electromagnetic scattering, [_J. Quant. Spectrosc. Radiat. Transfer_ **146**, 417–423](http://doi.org/10.1016/j.jqsrt.2014.02.011) (2014).

# Additional packages

## hyperfun

Gasteiger J., Wiegner M., Groß S., Freudenthaler V., Toledano C., Tesche M., and Kandler K. Modelling lidar-relevant optical properties of complex mineral dust aerosols, [_Tellus B_ **63**, 725–741](http://doi.org/10.1111/j.1600-0889.2011.00559.x) (2011).

## near\_field

D’Agostino S., Pompa P.P., Chiuri R., Phaneuf R.J., Britti D.G., Rinaldi R., Cingolani R., and Della Sala F. Enhanced fluorescence by metal nanospheres on metal substrates, [_Opt. Lett._ **34**, 2381–2383](http://doi.org/10.1364/OL.34.002381) (2009).

## pip

Schuh R. Arbitrary particle shape modeling in DDSCAT and validation of simulation results, in _Proceedings of the DDA-Workshop_, ed. Wriedt T. and Hoekstra A.G., [pp. 22–24](https://pdfs.semanticscholar.org/0db5/4bdd468a5daaa389e21485eacc5a481f8c8e.pdf) (2007).

# General DDA theory

## Review of the DDA theory

* Yurkin M.A. and Hoekstra A.G. The discrete dipole approximation: an overview and recent developments, [_J. Quant. Spectrosc. Radiat. Transfer_ **106**, 558–589](http://doi.org/10.1016/j.jqsrt.2007.01.034) (2007).
* Yurkin M.A. Discrete dipole approximation, _Light, Plasmonics and Particles_, eds. Menguc M.P. and Francoeur M., Elsevier, Amsterdam, [pp. 167–198](http://doi.org/10.1016/B978-0-323-99901-4.00020-2) (2023).

## Underlying volume-integral equation

Yurkin M.A. and Mishchenko M.I. Volume integral equation for electromagnetic scattering: Rigorous derivation and analysis for a set of multilayered particles with piecewise-smooth boundaries in a passive host medium, [_Phys. Rev. A_ **97**, 043824](http://doi.org/10.1103/physreva.97.043824) (2018).

## Convergence of DDA

Yurkin M.A., Maltsev V.P., and Hoekstra A.G. Convergence of the discrete dipole approximation. I. Theoretical analysis, [_J. Opt. Soc. Am. A_ **23**, 2578–2591](http://doi.org/10.1364/JOSAA.23.002578) (2006).

## Extrapolation technique

Yurkin M.A., Maltsev V.P., and Hoekstra A.G. Convergence of the discrete dipole approximation. II. An extrapolation technique to increase the accuracy, [_J. Opt. Soc. Am. A_ **23**, 2592–2601](http://doi.org/10.1364/JOSAA.23.002592) (2006).

## Symmetry tests for the DDA results

Schmidt K., Yurkin M.A., and Kahnert M. A case study on the reciprocity in light scattering computations, [_Opt. Express_ **20**, 23253–23274](http://doi.org/10.1364/OE.20.023253) (2012).

## Review of a point dipole

Moskalensky A.E. and Yurkin M.A. A point electric dipole: From basic optical properties to the fluctuation-dissipation theorem, [_Rev. Phys._ **6**, 100047](http://doi.org/10.1016/j.revip.2020.100047) (2021).
