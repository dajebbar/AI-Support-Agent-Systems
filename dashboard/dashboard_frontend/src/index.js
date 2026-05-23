# Dashboard Frontend - React

import React from 'react';
import ReactDOM from 'react-dom/client';
import Metrics from './Metrics';
import Logs from './Logs';
import Navbar from './Navbar';

const root = ReactDOM.createRoot(document.getElementById('root'));

root.render(<div className='dashboard'>
  <Navbar/>
  <div className='content'>
    <Metrics/>
    <Logs/>
  </div>
</div>);