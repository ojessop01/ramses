subroutine condinit(x,u,dx,nn)
  use amr_parameters
  use hydro_parameters
  implicit none
  integer ::nn                            ! Number of cells
  real(dp)::dx                            ! Cell size
  real(dp),dimension(1:nvector,1:nvar)::u ! Conservative variables
  real(dp),dimension(1:nvector,1:ndim)::x ! Cell center position.
  !================================================================
  ! Uniform flow along x with a passive scalar.
  !================================================================
  integer::i
  real(dp),dimension(1:nvector,1:nvar),save::q   ! Primitive variables
  real(dp)::h,lor

  ! Call built-in initial condition generator
  call region_condinit(x,q,dx,nn)

  do i=1,nn
     q(i,6)=1.0d0+0.5d0*sin(2.0d0*acos(-1.0d0)*x(i,1))
     h=1.0d0+gamma/(gamma-1.0d0)*q(i,5)/q(i,1)
     lor=1.0d0/sqrt(1.0d0-q(i,2)**2-q(i,3)**2-q(i,4)**2)
     u(i,1)=q(i,1)*lor
     u(i,2)=lor**2*q(i,1)*h*q(i,2)
     u(i,3)=lor**2*q(i,1)*h*q(i,3)
     u(i,4)=lor**2*q(i,1)*h*q(i,4)
     u(i,5)=lor**2*q(i,1)*h-q(i,5)
     u(i,6)=q(i,6)*q(i,1)*lor
  end do

end subroutine condinit
