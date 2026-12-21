# First part of the run, without output groups
mpirun -np 2 ../../../bin/test_exe_3d first-run.nml

# Create one directory per process, group_00001 also contains the files written once per output
mkdir -p output_00002/group_00001 output_00002/group_00002 output_00003/group_00001 output_00003/group_00002
mv output_00002/*.out00002 output_00002/group_00002
mv output_00002/*.* output_00002/group_00001

# IOGROUPSIZEREP and withoutmkdir can only be set in the source code, so compile again with a modified file
sed 's/IOGROUPSIZEREP=0/IOGROUPSIZEREP=1/; s/withoutmkdir=.false./withoutmkdir=.true./' ../../../amr/amr_parameters.f90 > amr_parameters.f90
make -C ../../../bin clean
make -C ../../../bin EXEC=test_exe_ MPI=1 NDIM=3 SOLVER=hydro PATCH=../tests/sink/restart-groups
rm -f amr_parameters.f90
