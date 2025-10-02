import React, { useState, useEffect } from 'react';

function Materials({ user }) {
  const [materials, setMaterials] = useState([]);
  const [courses, setCourses] = useState([]);
  const [selectedCourse, setSelectedCourse] = useState('');
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    fetchMaterials();
    fetchCourses();
  }, []);

  const fetchMaterials = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/materials', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      
      const data = await response.json();
      
      if (data.success) {
        setMaterials(data.materials || []);
      }
    } catch (error) {
      console.error('Error fetching materials:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchCourses = async () => {
    try {
      const token = localStorage.getItem('token');
      const response = await fetch('/api/courses', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      
      const data = await response.json();
      
      if (data.success) {
        setCourses(data.courses || []);
      }
    } catch (error) {
      console.error('Error fetching courses:', error);
    }
  };

  const filteredMaterials = materials.filter(material => {
    const matchesSearch = material.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         material.description.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesCourse = !selectedCourse || material.course === selectedCourse;
    return matchesSearch && matchesCourse;
  });

  if (loading) {
    return <div className="loading">Loading materials...</div>;
  }

  return (
    <div className="container">
      <h1>📚 Study Materials</h1>
      
      {/* Filters */}
      <div className="card">
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
          <div className="form-group">
            <label htmlFor="search">Search Materials:</label>
            <input
              type="text"
              id="search"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              placeholder="Search by title or description..."
            />
          </div>
          
          <div className="form-group">
            <label htmlFor="course">Filter by Course:</label>
            <select
              id="course"
              value={selectedCourse}
              onChange={(e) => setSelectedCourse(e.target.value)}
            >
              <option value="">All Courses</option>
              {courses.map(course => (
                <option key={course} value={course}>{course}</option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {/* Materials Grid */}
      <div className="materials-grid">
        {filteredMaterials.length > 0 ? (
          filteredMaterials.map(material => (
            <div key={material.id} className="material-card">
              <h3>{material.title}</h3>
              <p><strong>Course:</strong> {material.course}</p>
              <p><strong>Type:</strong> {material.type}</p>
              <p>{material.description}</p>
              <p><strong>Uploaded by:</strong> {material.uploaded_by}</p>
              <small style={{ color: '#666' }}>
                {new Date(material.created_at).toLocaleDateString()}
              </small>
              <div style={{ marginTop: '15px' }}>
                <a 
                  href={`/api/download/${material.id}`}
                  className="btn btn-primary"
                  download
                >
                  📥 Download
                </a>
              </div>
            </div>
          ))
        ) : (
          <div className="card">
            <p>No materials found matching your criteria.</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default Materials;