# IOGROUPSIZE can only be set in the source code, so compile again with a modified file
sed 's/IOGROUPSIZE=0/IOGROUPSIZE=2/' ../../../amr/amr_parameters.f90 > amr_parameters.f90
make -C ../../../bin clean
make -C ../../../bin EXEC=test_exe_ MPI=1 NDIM=3 NPSCAL=2 SOLVER=hydro PATCH=../tests/star/sf-log-iogroup
rm -f amr_parameters.f90
