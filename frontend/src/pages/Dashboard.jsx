import Navbar from "../components/Navbar";
import HCPForm from "../components/HCPForm";
import ChatBox from "../components/ChatBox";

function Dashboard() {
  return (
    <>
      <Navbar />

      <div className="container mt-4">

        <div className="row">

          <div className="col-md-5">
            <HCPForm />
          </div>

          <div className="col-md-7">
            <ChatBox />
          </div>

        </div>

      </div>
    </>
  );
}

export default Dashboard;