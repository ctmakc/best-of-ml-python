import React, { useState, useEffect } from 'react';
import {
  Container,
  Typography,
  Box,
  Card,
  CardContent,
  Button,
  TextField,
  Grid,
  LinearProgress,
  Alert,
  Chip,
  Paper,
  List,
  ListItem,
  ListItemText,
  ListItemIcon
} from '@mui/material';
import {
  Business,
  TrendingUp,
  Computer,
  Create,
  Search,
  CheckCircle,
  Schedule,
  Error
} from '@mui/icons-material';
import axios from 'axios';

function App() {
  const [businessRequest, setBusinessRequest] = useState({
    business_type: 'e-commerce',
    industry: '',
    target_market: '',
    budget: '',
    timeline: '',
    location: 'Москва',
    additional_requirements: ''
  });
  
  const [currentTask, setCurrentTask] = useState(null);
  const [taskStatus, setTaskStatus] = useState(null);
  const [agents, setAgents] = useState([]);
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    loadAgents();
  }, []);

  useEffect(() => {
    if (currentTask) {
      const interval = setInterval(() => {
        checkTaskStatus();
      }, 2000);
      return () => clearInterval(interval);
    }
  }, [currentTask]);

  const loadAgents = async () => {
    try {
      const response = await axios.get('/agents');
      setAgents(response.data);
    } catch (error) {
      console.error('Ошибка загрузки агентов:', error);
    }
  };

  const handleInputChange = (field, value) => {
    setBusinessRequest(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const createBusiness = async () => {
    setIsLoading(true);
    try {
      const response = await axios.post('/business/create', businessRequest);
      setCurrentTask(response.data.task_id);
      setTaskStatus({
        status: 'started',
        progress: 0,
        current_stage: 'Инициализация'
      });
    } catch (error) {
      console.error('Ошибка создания бизнеса:', error);
      alert('Ошибка при создании бизнеса');
    }
    setIsLoading(false);
  };

  const checkTaskStatus = async () => {
    if (!currentTask) return;
    
    try {
      const response = await axios.get(`/business/${currentTask}/status`);
      setTaskStatus(response.data);
      
      if (response.data.status === 'completed' || response.data.status === 'failed') {
        // Задача завершена
      }
    } catch (error) {
      console.error('Ошибка проверки статуса:', error);
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed': return 'success';
      case 'failed': return 'error';
      case 'in_progress': return 'primary';
      default: return 'default';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed': return <CheckCircle />;
      case 'failed': return <Error />;
      case 'in_progress': return <Schedule />;
      default: return <Schedule />;
    }
  };

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h3" component="h1" gutterBottom align="center" color="primary">
        🎼 AI Business Orchestra
      </Typography>
      
      <Typography variant="h6" align="center" color="text.secondary" paragraph>
        Система оркестрации ИИ-агентов для автоматизации бизнес-процессов
      </Typography>

      <Grid container spacing={4}>
        {/* Форма создания бизнеса */}
        <Grid item xs={12} md={6}>
          <Card>
            <CardContent>
              <Typography variant="h5" gutterBottom>
                Создать новый бизнес
              </Typography>
              
              <Box component="form" sx={{ mt: 2 }}>
                <TextField
                  fullWidth
                  label="Отрасль"
                  value={businessRequest.industry}
                  onChange={(e) => handleInputChange('industry', e.target.value)}
                  margin="normal"
                  placeholder="например: детские товары"
                />
                
                <TextField
                  fullWidth
                  label="Целевая аудитория"
                  value={businessRequest.target_market}
                  onChange={(e) => handleInputChange('target_market', e.target.value)}
                  margin="normal"
                  placeholder="например: молодые родители 25-35 лет"
                />
                
                <TextField
                  fullWidth
                  label="Бюджет (руб.)"
                  type="number"
                  value={businessRequest.budget}
                  onChange={(e) => handleInputChange('budget', e.target.value)}
                  margin="normal"
                />
                
                <TextField
                  fullWidth
                  label="Временные рамки"
                  value={businessRequest.timeline}
                  onChange={(e) => handleInputChange('timeline', e.target.value)}
                  margin="normal"
                  placeholder="например: 3 месяца"
                />
                
                <TextField
                  fullWidth
                  label="Дополнительные требования"
                  multiline
                  rows={3}
                  value={businessRequest.additional_requirements}
                  onChange={(e) => handleInputChange('additional_requirements', e.target.value)}
                  margin="normal"
                />
                
                <Button
                  fullWidth
                  variant="contained"
                  size="large"
                  onClick={createBusiness}
                  disabled={isLoading || !businessRequest.industry || !businessRequest.target_market}
                  sx={{ mt: 3 }}
                >
                  {isLoading ? 'Создаем...' : 'Создать бизнес'}
                </Button>
              </Box>
            </CardContent>
          </Card>
        </Grid>

        {/* Статус выполнения */}
        <Grid item xs={12} md={6}>
          {taskStatus && (
            <Card>
              <CardContent>
                <Typography variant="h5" gutterBottom>
                  Статус выполнения
                </Typography>
                
                <Box sx={{ mb: 2 }}>
                  <Chip
                    icon={getStatusIcon(taskStatus.status)}
                    label={taskStatus.status}
                    color={getStatusColor(taskStatus.status)}
                    sx={{ mb: 1 }}
                  />
                  
                  {taskStatus.current_stage && (
                    <Typography variant="body2" color="text.secondary">
                      Текущий этап: {taskStatus.current_stage}
                    </Typography>
                  )}
                </Box>
                
                <LinearProgress
                  variant="determinate"
                  value={taskStatus.progress || 0}
                  sx={{ mb: 2 }}
                />
                
                <Typography variant="body2" align="center">
                  {Math.round(taskStatus.progress || 0)}% завершено
                </Typography>
                
                {taskStatus.active_agents && taskStatus.active_agents.length > 0 && (
                  <Box sx={{ mt: 2 }}>
                    <Typography variant="subtitle2" gutterBottom>
                      Активные агенты:
                    </Typography>
                    {taskStatus.active_agents.map((agent, index) => (
                      <Chip key={index} label={agent} size="small" sx={{ mr: 1, mb: 1 }} />
                    ))}
                  </Box>
                )}
                
                {taskStatus.completed_stages && taskStatus.completed_stages.length > 0 && (
                  <Box sx={{ mt: 2 }}>
                    <Typography variant="subtitle2" gutterBottom>
                      Завершенные этапы:
                    </Typography>
                    {taskStatus.completed_stages.map((stage, index) => (
                      <Chip
                        key={index}
                        label={stage}
                        color="success"
                        size="small"
                        sx={{ mr: 1, mb: 1 }}
                      />
                    ))}
                  </Box>
                )}
              </CardContent>
            </Card>
          )}
          
          {/* Список агентов */}
          <Card sx={{ mt: 2 }}>
            <CardContent>
              <Typography variant="h5" gutterBottom>
                Доступные агенты
              </Typography>
              
              <List>
                {agents.map((agent, index) => (
                  <ListItem key={index}>
                    <ListItemIcon>
                      {agent.agent_type === 'research' && <Search />}
                      {agent.agent_type === 'business_analyst' && <Business />}
                      {agent.agent_type === 'marketing' && <TrendingUp />}
                      {agent.agent_type === 'developer' && <Computer />}
                      {agent.agent_type === 'content' && <Create />}
                    </ListItemIcon>
                    <ListItemText
                      primary={agent.name}
                      secondary={
                        <Box>
                          <Typography variant="body2" color="text.secondary">
                            Статус: {agent.is_busy ? 'Занят' : 'Свободен'}
                          </Typography>
                          {agent.current_task && (
                            <Typography variant="body2" color="text.secondary">
                              Задача: {agent.current_task}
                            </Typography>
                          )}
                        </Box>
                      }
                    />
                    <Chip
                      label={agent.is_busy ? 'Занят' : 'Свободен'}
                      color={agent.is_busy ? 'error' : 'success'}
                      size="small"
                    />
                  </ListItem>
                ))}
              </List>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
      
      {/* Информационные карточки */}
      <Grid container spacing={2} sx={{ mt: 4 }}>
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <Search color="primary" sx={{ fontSize: 40, mb: 1 }} />
            <Typography variant="h6">Исследование</Typography>
            <Typography variant="body2" color="text.secondary">
              Анализ рынка и конкурентов
            </Typography>
          </Paper>
        </Grid>
        
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <Business color="primary" sx={{ fontSize: 40, mb: 1 }} />
            <Typography variant="h6">Бизнес-план</Typography>
            <Typography variant="body2" color="text.secondary">
              Создание детального бизнес-плана
            </Typography>
          </Paper>
        </Grid>
        
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <TrendingUp color="primary" sx={{ fontSize: 40, mb: 1 }} />
            <Typography variant="h6">Маркетинг</Typography>
            <Typography variant="body2" color="text.secondary">
              Стратегия продвижения
            </Typography>
          </Paper>
        </Grid>
        
        <Grid item xs={12} sm={6} md={3}>
          <Paper sx={{ p: 2, textAlign: 'center' }}>
            <Computer color="primary" sx={{ fontSize: 40, mb: 1 }} />
            <Typography variant="h6">Разработка</Typography>
            <Typography variant="body2" color="text.secondary">
              Создание веб-сайта
            </Typography>
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
}

export default App;