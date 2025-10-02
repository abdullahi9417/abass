import React, { useState, useEffect } from 'react';

function AdminPanel({ user }) {
  const [activeTab, setActiveTab] = useState('materials');
  const [materials, setMaterials] = useState([]);
  const [announcements, setAnnouncements] = useState([]);
  const [events, setEvents] = useState([]);
  const [newMaterial, setNewMaterial] = useState({
    title: '',
    description: '',
    course: '',
    type: '',
    file: null
  });
  const [newAnnouncement, setNewAnnouncement] = useState({
    title: '',
    content: ''
  });
  const [newEvent, setNewEvent] = useState({
    title: '',
    description: '',
    event_date: ''
  });

  useEffect(() => {
    if (activeTab === 'materials') fetchMaterials();
    if (activeTab === 'announcements') fetchAnnouncements();
    if (activeTab === 'events') fetchEvents();
  }, [activeTab]);

  const fetchMaterials = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/admin/materials', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      const data = await response.json();
      if (data.success) setMaterials(data.materials || []);
    } catch (error) {
      console.error('Error fetching materials:', error);
    }
  };

  const fetchAnnouncements = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/admin/announcements', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      const data = await response.json();
      if (data.success) setAnnouncements(data.announcements || []);
    } catch (error) {
      console.error('Error fetching announcements:', error);
    }
  };

  const fetchEvents = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/admin/events', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      const data = await response.json();
      if (data.success) setEvents(data.events || []);
    } catch (error) {
      console.error('Error fetching events:', error);
    }
  };

  const handleMaterialSubmit = async (e) => {
    e.preventDefault();
    const formData = new FormData();
    Object.keys(newMaterial).forEach(key => {
      formData.append(key, newMaterial[key]);
    });

    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/admin/materials', {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${token}` },
        body: formData
      });
      
      const data = await response.json();
      if (data.success) {
        setNewMaterial({ title: '', description: '', course: '', type: '', file: null });
        fetchMaterials();
        alert('Material uploaded successfully!');
      }
    } catch (error) {
      console.error('Error uploading material:', error);
    }
  };

  const handleAnnouncementSubmit = async (e) => {
    e.preventDefault();
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/admin/announcements', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(newAnnouncement)
      });
      
      const data = await response.json();
      if (data.success) {
        setNewAnnouncement({ title: '', content: '' });
        fetchAnnouncements();
        alert('Announcement created successfully!');
      }
    } catch (error) {
      console.error('Error creating announcement:', error);
    }
  };

  const handleEventSubmit = async (e) => {
    e.preventDefault();
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/admin/events', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(newEvent)
      });
      
      const data = await response.json();
      if (data.success) {
        setNewEvent({ title: '', description: '', event_date: '' });
        fetchEvents();
        alert('Event created successfully!');
      }
    } catch (error) {
      console.error('Error creating event:', error);
    }
  };

  return (
    <div className="container">
      <h1>🔧 Admin Panel</h1>
      
      {/* Tab Navigation */}
      <div className="card">
        <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
          {['materials', 'announcements', 'events'].map(tab => (
            <button
              key={tab}
              className={`btn ${activeTab === tab ? 'btn-primary' : 'btn-secondary'}`}
              onClick={() => setActiveTab(tab)}
            >
              {tab.charAt(0).toUpperCase() + tab.slice(1)}
            </button>
          ))}
        </div>

        {/* Materials Tab */}
        {activeTab === 'materials' && (
          <div>
            <h3>Upload Study Material</h3>
            <form onSubmit={handleMaterialSubmit}>
              <div className="form-group">
                <label>Title:</label>
                <input
                  type="text"
                  value={newMaterial.title}
                  onChange={(e) => setNewMaterial({...newMaterial, title: e.target.value})}
                  required
                />
              </div>
              <div className="form-group">
                <label>Description:</label>
                <textarea
                  value={newMaterial.description}
                  onChange={(e) => setNewMaterial({...newMaterial, description: e.target.value})}
                  required
                />
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
                <div className="form-group">
                  <label>Course:</label>
                  <input
                    type="text"
                    value={newMaterial.course}
                    onChange={(e) => setNewMaterial({...newMaterial, course: e.target.value})}
                    required
                  />
                </div>
                <div className="form-group">
                  <label>Type:</label>
                  <select
                    value={newMaterial.type}
                    onChange={(e) => setNewMaterial({...newMaterial, type: e.target.value})}
                    required
                  >
                    <option value="">Select Type</option>
                    <option value="Lecture Notes">Lecture Notes</option>
                    <option value="Assignment">Assignment</option>
                    <option value="Study Guide">Study Guide</option>
                    <option value="Past Paper">Past Paper</option>
                    <option value="Reference">Reference</option>
                  </select>
                </div>
              </div>
              <div className="form-group">
                <label>File:</label>
                <input
                  type="file"
                  onChange={(e) => setNewMaterial({...newMaterial, file: e.target.files[0]})}
                  required
                />
              </div>
              <button type="submit" className="btn btn-primary">Upload Material</button>
            </form>

            <h3 style={{ marginTop: '30px' }}>Existing Materials</h3>
            <div className="materials-grid">
              {materials.map(material => (
                <div key={material.id} className="material-card">
                  <h4>{material.title}</h4>
                  <p><strong>Course:</strong> {material.course}</p>
                  <p><strong>Type:</strong> {material.type}</p>
                  <small>{new Date(material.created_at).toLocaleDateString()}</small>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Announcements Tab */}
        {activeTab === 'announcements' && (
          <div>
            <h3>Create Announcement</h3>
            <form onSubmit={handleAnnouncementSubmit}>
              <div className="form-group">
                <label>Title:</label>
                <input
                  type="text"
                  value={newAnnouncement.title}
                  onChange={(e) => setNewAnnouncement({...newAnnouncement, title: e.target.value})}
                  required
                />
              </div>
              <div className="form-group">
                <label>Content:</label>
                <textarea
                  value={newAnnouncement.content}
                  onChange={(e) => setNewAnnouncement({...newAnnouncement, content: e.target.value})}
                  required
                />
              </div>
              <button type="submit" className="btn btn-primary">Create Announcement</button>
            </form>

            <h3 style={{ marginTop: '30px' }}>Recent Announcements</h3>
            {announcements.map(announcement => (
              <div key={announcement.id} className="card">
                <h4>{announcement.title}</h4>
                <p>{announcement.content}</p>
                <small>{new Date(announcement.created_at).toLocaleDateString()}</small>
              </div>
            ))}
          </div>
        )}

        {/* Events Tab */}
        {activeTab === 'events' && (
          <div>
            <h3>Create Event</h3>
            <form onSubmit={handleEventSubmit}>
              <div className="form-group">
                <label>Title:</label>
                <input
                  type="text"
                  value={newEvent.title}
                  onChange={(e) => setNewEvent({...newEvent, title: e.target.value})}
                  required
                />
              </div>
              <div className="form-group">
                <label>Description:</label>
                <textarea
                  value={newEvent.description}
                  onChange={(e) => setNewEvent({...newEvent, description: e.target.value})}
                  required
                />
              </div>
              <div className="form-group">
                <label>Event Date:</label>
                <input
                  type="datetime-local"
                  value={newEvent.event_date}
                  onChange={(e) => setNewEvent({...newEvent, event_date: e.target.value})}
                  required
                />
              </div>
              <button type="submit" className="btn btn-primary">Create Event</button>
            </form>

            <h3 style={{ marginTop: '30px' }}>Upcoming Events</h3>
            {events.map(event => (
              <div key={event.id} className="card">
                <h4>{event.title}</h4>
                <p>{event.description}</p>
                <small>{new Date(event.event_date).toLocaleDateString()}</small>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

export default AdminPanel;