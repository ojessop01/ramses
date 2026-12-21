# IOGROUPSIZEREP can only be set in the source code, so compile again with a modified file
sed 's/IOGROUPSIZEREP=0/IOGROUPSIZEREP=1/' ../../../amr/amr_parameters.f90 > amr_parameters.f90
make -C ../../../bin clean
make -C ../../../bin EXEC=test_exe_ MPI=1 NDIM=1 SOLVER=hydro PATCH=../tests/hydro/output-groups
rm -f amr_parameters.f90
