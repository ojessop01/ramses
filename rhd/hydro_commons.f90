module hydro_commons
  use amr_parameters
  use hydro_parameters
  real(dp),allocatable,dimension(:,:)::uold,unew ! State vector and its update
  real(dp),allocatable,dimension(:,:)::fluxes ! Mass flux on the faces of the cells
  real(dp),allocatable,dimension(:)::pstarold,pstarnew ! Stellar momentum and its update
  real(dp),allocatable,dimension(:)::divu,enew ! Non conservative variables
  real(dp),allocatable,dimension(:)::rho_eq,p_eq ! Strict hydrostatic equilibrium
  real(dp)::mass_tot=0.0D0,mass_tot_0=0.0D0
  real(dp)::e_tot_0=0d0,e_tot=0d0
  real(dp)::mom_tot_0=0d0,mom_tot=0d0
  real(dp)::lor_max=1d0
end module hydro_commons

module const
  use amr_parameters
  real(dp),parameter::bigreal = 1.0_dp*1.0d+30
  real(dp),parameter::zero = 0.0_dp
  real(dp),parameter::one = 1.0_dp
  real(dp),parameter::two = 2.0_dp
  real(dp),parameter::three = 3.0_dp
  real(dp),parameter::four = 4.0_dp
  real(dp),parameter::two3rd = 2.0_dp/3.0_dp
  real(dp),parameter::half = 1.0_dp/2.0_dp
  real(dp),parameter::third = 1.0_dp/3.0_dp
  real(dp),parameter::forth = 1.0_dp/4.0_dp
  real(dp),parameter::sixth = 1.0_dp/6.0_dp
end module const
