import { useState } from "react";
import api from "../services/api";

function HCPForm() {
  const [doctor_name, setDoctorName] = useState("");
  const [speciality, setSpeciality] = useState("");
  const [hospital, setHospital] = useState("");
  const [city, setCity] = useState("");

  const addHCP = async () => {
    try {
      const res = await api.post("/hcp/add", {
        doctor_name,
        speciality,
        hospital,
        city,
      });

      alert("✅ HCP Added Successfully");

      setDoctorName("");
      setSpeciality("");
      setHospital("");
      setCity("");

      console.log(res.data);
    } catch (err) {
      console.error(err);
      alert("❌ Error while adding HCP");
    }
  };

  return (
    <div className="container mt-4">

      <div className="card shadow p-4">

        <h3 className="mb-3">Add Healthcare Professional</h3>

        <input
          className="form-control mb-3"
          placeholder="Doctor Name"
          value={doctor_name}
          onChange={(e) => setDoctorName(e.target.value)}
        />

        <input
          className="form-control mb-3"
          placeholder="Speciality"
          value={speciality}
          onChange={(e) => setSpeciality(e.target.value)}
        />

        <input
          className="form-control mb-3"
          placeholder="Hospital"
          value={hospital}
          onChange={(e) => setHospital(e.target.value)}
        />

        <input
          className="form-control mb-3"
          placeholder="City"
          value={city}
          onChange={(e) => setCity(e.target.value)}
        />

        <button
          className="btn btn-primary"
          onClick={addHCP}
        >
          Add HCP
        </button>

      </div>

    </div>
  );
}

export default HCPForm;