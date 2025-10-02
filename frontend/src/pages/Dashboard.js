import React, { useState, useEffect } from 'react';

function Dashboard({ user }) {
  const [announcements, setAnnouncements] = useState([]);
  const [upcomingEvents, setUpcomingEvents] = useState([]);
  const [recentMaterials, setRecentMaterials] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/dashboard', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      
      const data = await response.json();
      
      if (data.success) {
        setAnnouncements(data.announcements || []);
        setUpcomingEvents(data.events || []);
        setRecentMaterials(data.materials || []);
      }
    } catch (error) {
      console.error('Error fetching dashboard data:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  return (
    <div className="container">
      <h1>Welcome to Your Dashboard</h1>
      
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '20px' }}>
        {/* Announcements */}
        <div className="card">
          <h3>📢 Recent Announcements</h3>
          {announcements.length > 0 ? (
            announcements.map(announcement => (
              <div key={announcement.id} style={{ borderBottom: '1px solid #eee', padding: '10px 0' }}>
                <h4>{announcement.title}</h4>
                <p>{announcement.content}</p>
                <small style={{ color: '#666' }}>
                  {new Date(announcement.created_at).toLocaleDateString()}
                </small>
              </div>
            ))
          ) : (
            <p>No recent announcements</p>
          )}
        </div>

        {/* Upcoming Events */}
        <div className="card">
          <h3>📅 Upcoming Events</h3>
          {upcomingEvents.length > 0 ? (
            upcomingEvents.map(event => (
              <div key={event.id} style={{ borderBottom: '1px solid #eee', padding: '10px 0' }}>
                <h4>{event.title}</h4>
                <p>{event.description}</p>
                <small style={{ color: '#666' }}>
                  {new Date(event.event_date).toLocaleDateString()}
                </small>
              </div>
            ))
          ) : (
            <p>No upcoming events</p>
          )}
        </div>

        {/* Recent Materials */}
        <div className="card">
          <h3>📚 Recent Study Materials</h3>
          {recentMaterials.length > 0 ? (
            recentMaterials.map(material => (
              <div key={material.id} style={{ borderBottom: '1px solid #eee', padding: '10px 0' }}>
                <h4>{material.title}</h4>
                <p>Course: {material.course}</p>
                <a 
                  href={`/api/download/${material.id}`}
                  className="btn btn-primary"
                  style={{ fontSize: '12px', padding: '5px 10px' }}
                >
                  Download
                </a>
              </div>
            ))
          ) : (
            <p>No recent materials</p>
          )}
        </div>
      </div>

      {/* Quick Stats */}
      <div className="card" style={{ marginTop: '20px' }}>
        <h3>📊 Quick Stats</h3>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '20px', textAlign: 'center' }}>
          <div>
            <h2 style={{ color: '#007bff', margin: '0' }}>{announcements.length}</h2>
            <p>Announcements</p>
          </div>
          <div>
            <h2 style={{ color: '#28a745', margin: '0' }}>{upcomingEvents.length}</h2>
            <p>Upcoming Events</p>
          </div>
          <div>
            <h2 style={{ color: '#ffc107', margin: '0' }}>{recentMaterials.length}</h2>
            <p>Available Materials</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;