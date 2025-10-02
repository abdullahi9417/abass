import React from 'react';
import { Link } from 'react-router-dom';

function Navbar({ user, onLogout }) {
  return (
    <nav className="navbar">
      <h1>Student Resource Platform</h1>
      <div>
        <span>Welcome, {user.name}!</span>
        <nav>
          <ul>
            <li><Link to="/dashboard">Dashboard</Link></li>
            <li><Link to="/materials">Materials</Link></li>
            {user.role === 'admin' && (
              <li><Link to="/admin">Admin Panel</Link></li>
            )}
            <li>
              <button onClick={onLogout} className="btn btn-secondary">
                Logout
              </button>
            </li>
          </ul>
        </nav>
      </div>
    </nav>
  );
}

export default Navbar;