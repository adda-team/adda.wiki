This list is far from being complete, therefore please send your questions to [adda-discuss@googlegroups.com](mailto:adda-discuss@googlegroups.com).

<!-- toc -->

- [General](#general)
  * [What is the official name of the code? What does A stands for?](#what-is-the-official-name-of-the-code-What-does-a-stands-for)
  * [I am new to ADDA and want to simulate ... What should I start with?](#i-am-new-to-adda-and-want-to-simulate--what-should-i-start-with)
  * [How to actually run ADDA?](#how-to-actually-run-adda)
  * [Do you have GUI/wrapper for ADDA? Can ADDA plot its results?](#do-you-have-guiwrapper-for-adda-can-adda-plot-its-results)
- [Defining scattering problem](#defining-scattering-problem)
  * [How to simulate light scattering by a particle which shape can not be described by any of the ADDA predefined shapes?](#how-to-simulate-light-scattering-by-a-particle-which-shape-can-not-be-described-by-any-of-the-adda-predefined-shapes)
  * [How to visualize shape files of ADDA?](#how-to-visualize-shape-files-of-adda)
  * [How to simulate scattering of a beam, which is not implemented as one of ADDA predefined options?](#how-to-simulate-scattering-of-a-beam-which-is-not-implemented-as-one-of-adda-predefined-options)
  * [How to simulate light scattering by a particle embedded in a homogeneous non-absorbing medium?](#how-to-simulate-light-scattering-by-a-particle-embedded-in-a-homogeneous-non-absorbing-medium)
  * [How to calculate scattering by a particle near or inside the infinite plane-parallel plane substrate?](#how-to-calculate-scattering-by-a-particle-near-or-inside-the-infinite-plane-parallel-plane-substrate)
- [Calculated quantities](#calculated-quantities)
  * [How is the Mueller matrix, produced by ADDA, defined and/or normalized?](#how-is-the-mueller-matrix-produced-by-adda-defined-andor-normalized)
  * [How to calculate near-field using ADDA?](#how-to-calculate-near-field-using-adda)
  * [How to calculate the wavelength spectrum of extinction/scattering/etc.?](#how-to-calculate-the-wavelength-spectrum-of-extinctionscatteringetc)
- [Troubleshooting](#troubleshooting)
  * [I run ADDA and get strange output (different from my expectations)](#i-run-adda-and-get-strange-output-different-from-my-expectations)
  * [Iterative solver breaks down](#iterative-solver-breaks-down)
  * [I have found a bug in ADDA](#i-have-found-a-bug-in-adda)

<!-- tocstop -->

# General

## What is the official name of the code? What does A stands for?

It is ADDA, traditionally pronounced /ˈɑddɑ/. Historically, it was "Amsterdam DDA", while "Advanced DDA" has been proposed by the community. The latter is flattering, but we still recommend just ADDA in any usage (e.g., "the ADDA code" or "the open-source code ADDA").

## I am new to ADDA and want to simulate ... What should I start with?

* Read [Home](Home) and other pages it links to.
* In particular, go through the [Tutorial](Tutorial) to understand basic ADDA functionality.
* Scan through the [manual](../blob/master/doc/manual.pdf) to understand where to get more details if needed.

## How to actually run ADDA? ##

ADDA is a _console_ application, which should be run from a terminal (not by clicking the mouse). On Windows
either use built-in `cmd.exe` or install one of Linux-type shells (like MSYS Bash or Git Bash) or FAR File Manager. Most simulation parameters are specified from the command line, try `adda -h` for a start. You can also run ADDA through a system call from any programming/scripting language.

## Do you have GUI/wrapper for ADDA? Can ADDA plot its results?

Yes, we do offer [Java-based GUI](https://github.com/adda-team/adda-gui) for beginning users. Also a few other [wrappers](Links#codes-that-use-adda) are available. Note, however, that development of ADDA is focused on its core functionality (that is efficient and large-scale simulations of interaction of electromagnetic waves with particles). Any kind of pre- and post-processing can be implemented by scripts or independent programs without changing the core code. Some examples can be found in [misc/](../tree/master/misc) folder. 

# Defining scattering problem

## How to simulate light scattering by a particle which shape can not be described by any of the ADDA predefined shapes?

The simplest is to specify your particle by a shape file. This file can be produced any programming language/software, but a number of available options are [listed here](Links#tools-that-operate-with-adda-inputoutput). ADDA itself contains a couple of auxiliary packages to produce shape files:

* Point-in-polyhedron (`misc/pip`, see [description](../blob/master/misc/pip/README.md)) allows transformation of [.obj](http://en.wikipedia.org/wiki/Wavefront_.obj_file) format (and several other common 3D formats) into the format readable by ADDA.
* Hyperfun (`misc/hyperfun`, see [description](../blob/master/misc/hyperfun/README.md)) provides a toolchain for working with [Hyperfun models](http://hyperfun.org).

Finally, if your shape can be easily  described in some parametric form and you are going to simulate a lot of particles with shapes from this class or if you think other users will probably simulate the same shapes, you are encouraged to [implement it inside ADDA](AddingShape).

## How to visualize shape files of ADDA?

A general solution for Windows is freely available software [LiteBil](http://users.abo.fi/jkniivil/litebil/). It allows both quick testing of shape files produced by ADDA or other software, and producing nice pictures for publication. Visualization of built-in shapes (varying their parameters) is possible with [ADDA GUI](https://github.com/adda-team/adda-gui) for any OS. Other options, including Python scripts are discussed in [this discussion](http://groups.google.com/group/adda-discuss/browse_thread/thread/c715bd07cc9274d8#).

## How to simulate scattering of a beam, which is not implemented as one of ADDA predefined options?

The simplest is to specify your incident field by a beam file. This file can be produced any programming language/software, but some available options are [listed here](Links#tools-that-operate-with-adda-inputoutput). Moreover, if you are going to run a lot of simulations with beams from this class or if you think other users will probably find this beam class useful, you are encouraged to [implement it inside ADDA](AddingBeam).


## How to simulate light scattering by a particle embedded in a homogeneous non-absorbing medium?

Just apply ADDA to an equivalent problem of a particle in vacuum with both wavelength and particle refractive index divided by the refractive index of the medium. Most of the calculated scattering quantities can then be used without modification. See section _Applicability of the DDA_ of the [manual](../blob/master/doc/manual.pdf) for details.

## How to calculate scattering by a particle near or inside the infinite plane-parallel plane substrate?

Starting from v.1.3b4 ADDA can rigorously and efficiently handle particles near the plane homogeneous substrate. Possible approximate approaches for more complicated cases, like multi-layered substrates or particles crossing the substrate, are discussed in Section _Extensions of the DDA_ of the [manual](../blob/master/doc/manual.pdf). See also [remaining issues](../labels/surf).

# Calculated quantities

## How is the Mueller matrix, produced by ADDA, defined and/or normalized?

It is defined as in Bohren & Huffman "Absorption and scattering of Light by Small Particles" (1983), and it is not normalized. Some other codes may compute Stokes scattering matrix, which is normalized so that 1,1-element is equal to 1 after averaging over the whole solid angle. This matrix should be multiplied by _πC_<sub>sca</sub>/_λ_<sup>2</sup> to get Mueller matrix. _C_<sub>sca</sub> is the scattering cross section for unpolarized light, equal to average of scattering cross sections for any two perpendicular incident polarizations. See section _Mueller matrix_ of the [manual](../blob/master/doc/manual.pdf) for more details.

## How to calculate near-field using ADDA?

We are currently working to implement this feature in a convenient manner ([#10](../issues/10)). For now there are two possible workarounds:

* (Recommended)  You may save voxel polarizations to file by ADDA and then use auxiliary package `misc/near_field` (see [description](../blob/master/misc/near_field/nearfield_manual.txt)).
* Or you may extend the computational box with "dummy" voxels located at points where you wish to calculate near-field (for a rectangular grid, see `embed_and_join` from [ADDA geometry tools](https://bitbucket.org/planetarysystemresearch/adda-geometry-tools)). Saving the internal fields by ADDA will then produce the desired result, but at expense of extra computational time. Please see the section _Near-field_ of the [manual](../blob/master/doc/manual.pdf) for details.

## How to calculate the wavelength spectrum of extinction/scattering/etc.?

Currently there is no automatic way to do it, although we plan to implement it ([#35](../issues/35)). Currently one may either perform separate simulation for each value of wavelength, or semi-automate this process by some kind of script or wrapper. The latter options are discussed in comments to [#35](../issues/35).

# Troubleshooting

## I run ADDA and get strange output (different from my expectations)

* Make sure you are using the latest version of ADDA. Read carefully the relevant parts of the [manual](../blob/master/doc/manual.pdf).
* Check this FAQ.
* If that does not help, you're encouraged to send your question to [adda-discuss@googlegroups.com](mailto:adda-discuss@googlegroups.com). Please try to make your question as specific as possible. If your question is based on a particular run, provide all relevant input and output files, at least `log`.

## Iterative solver breaks down

Iterative solvers work reliably in the vast majority of cases. However, they are not guaranteed to converge always, which you may notice, e.g., when performing a lot of ADDA simulations (massive parameter sweeps). There are two types of break down:
* Random (or bad-luck) breakdowns happen for a certain unexpected combination of parameters. Usually, ADDA produces error message like `<solver> fails: <parameter> is too small (<value>)`. Try to vary the simulation parameter (particle size or refractive index) by as small as 0.01%. Alternatively, use an iterative solver from a different family, e.g., Bi-CGStab or CSYM instead of the default QMR. Such change also helps for certain Bessel beams with very small half-cone angles (e.g., CS', TEL, and TML beams of order 2), which are almost proportional to circularly-polarized plane waves.
* Stagnation with message like `Residual norm haven't decreased for maximum allowed number of iteration (<value>)`. This usually means that ADDA has reached its applicability limit in terms of particle sizes (relative to the wavelength) and refractive indices. Trying different iterative solvers may help somewhat, but there is no easy way to significantly extend the applicability limit. Increasing imaginary part of the refractive index (adding absorption) usually improves the convergence of the iterative solver. Note, however, that in rare cases the stagnation is caused by breakdown which is not properly detected by ADDA. Thus, trying the above advice for breakdowns is also an option.  

More details are given in Section _Iterative solver_ of the [manual](../blob/master/doc/manual.pdf).

## I have found a bug in ADDA

* Make sure you are using the latest version of ADDA. If you modified the code yourself, try the original release.
* Look at the list of known bugs at the [issue tracker](../labels/bug), maybe your bug is already known.
* Try to understand how exactly the bug occurs, write down the sequence of actions that lead to it.
* Please try to localize the bug, i.e. try to remove as much command line parameters as possible without removing the bug. Also try to use default versions of input files, which you have modified.
* [Submit your bug](../issues/new) to the issue tracker, including input files and makefiles that you used for compilation (if you changed any of the latter). Do not forget to include all the relevant output files, at least `log`. Please also include a brief description of your operation system and hardware. We will try to fix the bug as soon as possible.
