Shock tube on a uniform grid, restarted with `ngridmax` equal to the number of grids in the output,
so there is no free grid. `before-test.sh` does the first part of the run. Compiled with `DEBUG=1`.
With some versions of the UCX library, `DEBUG=1` also stops in `MPI_Init`. In this case, run it with
`OMPI_MCA_pml=ob1 OMPI_MCA_btl=self,sm OMPI_MCA_osc=^ucx`.
