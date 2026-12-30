import logo from '../assets/logo.jpg'; 

function Header() {
  return (
    <header className="site-header">
      <img src={logo} alt="Sunbeam Infotech Logo" className="header-logo" />
      <h2 className="header-title">Sunbeam Infotech</h2>
    </header>
  );
}

export default Header;