import React, { useEffect, useState } from 'react';
import {
  Grid,
  Paper,
  Typography,
  Box,
  Card,
  CardContent,
  LinearProgress,
  Chip,
} from '@mui/material';
import {
  TrendingUp,
  People,
  AttachMoney,
  Speed,
  Email,
} from '@mui/icons-material';
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import axios from 'axios';

const API_URL = 'http://localhost:8000/api';

interface Metrics {
  total_leads: number;
  qualified_leads: number;
  conversion_rate: number;
  avg_deal_size: number;
  revenue_this_month: number;
  pipeline_value: number;
  response_time_avg: number;
  follow_up_rate: number;
}

interface StatCardProps {
  title: string;
  value: string | number;
  icon: React.ReactElement;
  trend?: string;
  color: string;
}

const StatCard: React.FC<StatCardProps> = ({ title, value, icon, trend, color }) => (
  <Card sx={{ height: '100%' }}>
    <CardContent>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
        <Box>
          <Typography color="textSecondary" gutterBottom variant="body2">
            {title}
          </Typography>
          <Typography variant="h4" component="div" sx={{ fontWeight: 600, mb: 1 }}>
            {value}
          </Typography>
          {trend && (
            <Chip
              label={trend}
              size="small"
              color="success"
              icon={<TrendingUp />}
              sx={{ height: 24 }}
            />
          )}
        </Box>
        <Box
          sx={{
            bgcolor: color,
            borderRadius: 2,
            p: 1.5,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
          }}
        >
          {React.cloneElement(icon, { sx: { color: 'white', fontSize: 28 } })}
        </Box>
      </Box>
    </CardContent>
  </Card>
);

const Dashboard: React.FC = () => {
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchMetrics();
  }, []);

  const fetchMetrics = async () => {
    try {
      const response = await axios.get(`${API_URL}/metrics`);
      setMetrics(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching metrics:', error);
      // Use mock data for demo
      setMetrics({
        total_leads: 247,
        qualified_leads: 89,
        conversion_rate: 12.5,
        avg_deal_size: 25000,
        revenue_this_month: 487500,
        pipeline_value: 1112500,
        response_time_avg: 2.3,
        follow_up_rate: 87.5,
      });
      setLoading(false);
    }
  };

  const salesData = [
    { month: 'Янв', revenue: 125000, leads: 45 },
    { month: 'Фев', revenue: 185000, leads: 52 },
    { month: 'Мар', revenue: 235000, leads: 68 },
    { month: 'Апр', revenue: 310000, leads: 74 },
    { month: 'Май', revenue: 380000, leads: 89 },
    { month: 'Июн', revenue: 487500, leads: 102 },
  ];

  const leadSourceData = [
    { name: 'Веб-сайт', value: 35 },
    { name: 'Рекомендации', value: 28 },
    { name: 'Соц. сети', value: 20 },
    { name: 'Email', value: 12 },
    { name: 'Реклама', value: 5 },
  ];

  const pipelineData = [
    { stage: 'Новый', count: 45 },
    { stage: 'Контакт', count: 32 },
    { stage: 'Квалифицирован', count: 28 },
    { stage: 'Предложение', count: 18 },
    { stage: 'Сделка', count: 12 },
  ];

  const COLORS = ['#6366f1', '#8b5cf6', '#ec4899', '#f59e0b', '#10b981'];

  if (loading) {
    return <LinearProgress />;
  }

  return (
    <Box>
      <Typography variant="h4" gutterBottom sx={{ fontWeight: 700, mb: 3 }}>
        Обзор продаж
      </Typography>

      {/* Key Metrics */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Всего лидов"
            value={metrics?.total_leads || 0}
            icon={<People />}
            trend="+12.5%"
            color="#6366f1"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Квалифицированные"
            value={metrics?.qualified_leads || 0}
            icon={<TrendingUp />}
            trend="+8.2%"
            color="#8b5cf6"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Выручка в месяц"
            value={`${(metrics?.revenue_this_month || 0).toLocaleString('ru-RU')}₽`}
            icon={<AttachMoney />}
            trend="+24.8%"
            color="#10b981"
          />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard
            title="Время ответа (ч)"
            value={metrics?.response_time_avg.toFixed(1) || 0}
            icon={<Speed />}
            trend="-0.5ч"
            color="#f59e0b"
          />
        </Grid>
      </Grid>

      {/* Charts */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        <Grid item xs={12} md={8}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Динамика продаж
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={salesData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis yAxisId="left" />
                <YAxis yAxisId="right" orientation="right" />
                <Tooltip />
                <Legend />
                <Line
                  yAxisId="left"
                  type="monotone"
                  dataKey="revenue"
                  stroke="#6366f1"
                  strokeWidth={3}
                  name="Выручка (₽)"
                />
                <Line
                  yAxisId="right"
                  type="monotone"
                  dataKey="leads"
                  stroke="#8b5cf6"
                  strokeWidth={3}
                  name="Лиды"
                />
              </LineChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        <Grid item xs={12} md={4}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Источники лидов
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={leadSourceData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {leadSourceData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>
      </Grid>

      {/* Pipeline */}
      <Grid container spacing={3}>
        <Grid item xs={12}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 600 }}>
              Воронка продаж
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={pipelineData} layout="horizontal">
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis type="number" />
                <YAxis type="category" dataKey="stage" />
                <Tooltip />
                <Bar dataKey="count" fill="#6366f1" name="Количество лидов" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>
      </Grid>

      {/* Performance Metrics */}
      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
              <Typography variant="h6" sx={{ fontWeight: 600 }}>
                Конверсия
              </Typography>
              <Typography variant="h6" color="primary" sx={{ fontWeight: 700 }}>
                {metrics?.conversion_rate}%
              </Typography>
            </Box>
            <LinearProgress
              variant="determinate"
              value={metrics?.conversion_rate || 0}
              sx={{ height: 10, borderRadius: 5 }}
            />
            <Typography variant="body2" color="textSecondary" sx={{ mt: 1 }}>
              Цель: 15% | Текущая: {metrics?.conversion_rate}%
            </Typography>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          <Paper sx={{ p: 3 }}>
            <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 2 }}>
              <Typography variant="h6" sx={{ fontWeight: 600 }}>
                Follow-up Rate
              </Typography>
              <Typography variant="h6" color="primary" sx={{ fontWeight: 700 }}>
                {metrics?.follow_up_rate}%
              </Typography>
            </Box>
            <LinearProgress
              variant="determinate"
              value={metrics?.follow_up_rate || 0}
              sx={{ height: 10, borderRadius: 5 }}
              color="success"
            />
            <Typography variant="body2" color="textSecondary" sx={{ mt: 1 }}>
              Цель: 90% | Текущая: {metrics?.follow_up_rate}%
            </Typography>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default Dashboard;
